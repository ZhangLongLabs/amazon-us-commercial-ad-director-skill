#!/usr/bin/env python3
"""Check our internal storyboard manifest and optionally emit per-shot prompt briefs.
No generation, upload, or API invocation. Schema syntax and cross-field metadata
checks do not verify visual fidelity, truth, authorization, or real file existence.
"""
import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("jsonschema unavailable; schema not validated. Use manual checks or install it in your permitted environment.")

SCHEMA = Path(__file__).resolve().parents[1] / "references" / "storyboard-schema.json"

def load_strict(path):
    def obj(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError(f"Duplicate JSON key: {k}")
            result[k] = v
        return result
    def invalid_constant(value):
        raise ValueError(f"Non-standard JSON constant: {value}")
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=obj, parse_constant=invalid_constant)

def validate(data, ready=False):
    errors = []
    schema = load_strict(SCHEMA)
    Draft202012Validator.check_schema(schema)
    for e in Draft202012Validator(schema).iter_errors(data):
        errors.append(f"{'/'.join(map(str, e.absolute_path)) or '/'}: {e.message}")
    if errors:
        return errors
    maps = {}
    for group in ("assets", "locks", "claims", "shots"):
        table = {}
        for item in data[group]:
            if item["id"] in table:
                errors.append(f"Duplicate {group} id: {item['id']}")
            table[item["id"]] = item
        maps[group] = table
    # Disjoint ID namespace so an ID has unambiguous provenance
    all_ids = [item["id"] for group in maps for item in maps[group].values()]
    if len(set(all_ids)) != len(all_ids):
        errors.append("IDs collide across groups")
    assets, locks, claims = (maps[g] for g in ("assets", "locks", "claims"))
    def lookup(table, ids, origin):
        found = []
        for i in ids:
            if i not in table:
                errors.append(f"{origin}: unknown reference {i}")
            else:
                found.append(table[i])
        return found
    def approved(items, origin):
        if ready:
            for item in items:
                if item["status"] != "approved":
                    errors.append(f"{origin}: {item['id']} not approved")
        return items
    for lock in locks.values():
        lookup(assets, lock["asset_ids"], lock["id"])
    for claim in claims.values():
        lookup(assets, claim["evidence_ids"], claim["id"])
    board = data["contact_sheet"]
    campaign = data["campaign"]
    if board["enabled"]:
        if board["rows"] * board["cols"] < len(data["shots"]):
            errors.append("Preview board too small for shot count; choose larger grid or separate boards")
        if Fraction(*map(int, board["tile_ratio"].split(":"))) != Fraction(*map(int, campaign["ratio"].split(":"))):
            errors.append("Preview tile ratio differs from intended shot ratio; use matching tiles or separate explicit preview layout")
    if ready and campaign["script_status"] != "approved":
        errors.append("Script not approved")
    cursor = 0
    for s in data["shots"]:
        sid = s["id"]
        if s["in_ms"] != cursor or s["out_ms"] <= s["in_ms"]:
            errors.append(f"{sid}: timeline gap/overlap/nonpositive interval (expected start {cursor})")
        cursor = s["out_ms"]
        references = approved(lookup(assets, s["reference_ids"], sid), sid)
        shotlocks = approved(lookup(locks, s["lock_ids"], sid), sid)
        shotclaims = approved(lookup(claims, s["claim_ids"], sid), sid)
        for l in shotlocks:
            lock_assets = approved(lookup(assets, l["asset_ids"], l["id"]), l["id"])
            if ready and not lock_assets:
                errors.append(f"{l['id']}: missing source assets")
            if ready and not set(l["asset_ids"]).issubset(s["reference_ids"]):
                errors.append(f"{sid}: lock {l['id']} source not assigned to shot reference_ids")
        for c in shotclaims:
            proof = approved(lookup(assets, c["evidence_ids"], c["id"]), c["id"])
            if ready and not proof:
                errors.append(f"{c['id']}: missing evidence")
            if ready and any(p["truth"] not in ("real", "verified_3d") for p in proof):
                errors.append(f"{c['id']}: evidence is not real or verified")
        route, target, risk, view = (s[k] for k in ("route", "render_target", "risk", "product_view"))
        if route in ("live_action", "verified_cgi") and target != "none":
            errors.append(f"{sid}: live/verified CGI routes must use render_target=none")
        if route == "composite" and target != "background_only":
            errors.append(f"{sid}: composite route must keep product outside generated target")
        if route == "background_generation" and view != "none":
            errors.append(f"{sid}: background-generation route cannot render product")
        if route == "background_generation" and target != "full_frame":
            errors.append(f"{sid}: background-generation route renders a full environment frame")
        if route == "reference_edit" and target != "full_frame":
            errors.append(f"{sid}: reference edit needs full_frame; use composite for background_only")
        if risk == "R0" and (view != "none" or s["claim_ids"]):
            errors.append(f"{sid}: R0 must not show product or claim proof")
        if risk in ("R2", "R3") and route not in ("composite", "live_action", "verified_cgi"):
            errors.append(f"{sid}: high-risk product shot must composite genuine layer, use actual footage or verified CGI")
        if view == "unknown" and route not in ("live_action", "verified_cgi"):
            errors.append(f"{sid}: unknown angle must be obtained from actual footage or verified CGI, not generated")
        if view != "none" and not any(l["level"] == "hard" for l in shotlocks):
            errors.append(f"{sid}: visible product needs Hard Lock references")
        if ready and view == "unknown":
            errors.append(f"{sid}: angle still unknown; verify first")
        if ready and view != "none":
            if not any(a["role"] in ("product_photo","product_plate","live_action","verified_3d") and a["truth"] in ("real","verified_3d") for a in references):
                errors.append(f"{sid}: real/verified product asset missing")
        if ready and risk == "R3" and not any(a["role"] in ("live_action","verified_3d","screen_capture") and a["truth"] in ("real","verified_3d") for a in references):
            errors.append(f"{sid}: R3 lacks real operation/UI or verified CGI asset")
        if ready and route == "live_action" and not any(a["role"] == "live_action" and a["truth"] == "real" for a in references):
            errors.append(f"{sid}: actual footage asset not assigned")
        if ready and route == "verified_cgi" and not any(a["role"] == "verified_3d" and a["truth"] == "verified_3d" for a in references):
            errors.append(f"{sid}: verified model asset not assigned")
        for framekey in ("first_frame_id", "last_frame_id"):
            frameid = s["motion"][framekey]
            if frameid is not None:
                frame_assets = approved(lookup(assets, [frameid], f"{sid}/{framekey}"), sid)
                if any(a["role"] != "keyframe" for a in frame_assets):
                    errors.append(f"{sid}: {framekey} must reference keyframe asset")
        if ready and target != "none":
            if s["motion"]["first_frame_id"] is None:
                errors.append(f"{sid}: approved first frame missing")
            if s["qc"]["status"] != "approved":
                errors.append(f"{sid}: frame QC not approved")
    if cursor != campaign["total_ms"]:
        errors.append(f"Timeline ends {cursor}, expected {campaign['total_ms']} ms")
    return errors

def briefs(data):
    style = data["global_style"]
    refs = {a["id"]:a for a in data["assets"]}
    locks = {a["id"]:a for a in data["locks"]}
    for s in data["shots"]:
        still, m = s["still"], s["motion"]
        assigned = [refs[x] for x in s["reference_ids"]]
        lock_text = "; ".join(f'{locks[x]["attribute"]}: {locks[x]["value"]}' for x in s["lock_ids"])
        print(f'\n### {s["id"]} | {s["in_ms"]}–{s["out_ms"]} ms | {s["route"]}/{s["render_target"]} | {s["risk"]}')
        print("Assigned assets (actual upload/layers must be mapped by operator): " + ", ".join(f'{a["id"]}={a["role"]} [{a["status"]}]' for a in assigned))
        if s["render_target"] == "none":
            print("LIVE/CGI BRIEF ONLY:", still["composition"], still["subject_pose"], still["environment"], still["lighting"], m["camera"], m["action"], m["start_state"], m["end_state"], lock_text)
        else:
            bg = s["render_target"] == "background_only"
            if bg:
                # Subject_pose and lock data describe the post layer, not generation.
                text = f'Generate EMPTY background plate only, with unobstructed area for separate product compositing. Match desired framing: {still["composition"]}. {still["environment"]}. {still["lighting"]}. Avoid drawing product, markings or graphics.'
                print("Still prompt (background only; product refs not sent as generative subjects):", text, f'Frame {data["campaign"]["ratio"]}. {style["palette"]}; {style["light"]}; {style["look"]}; {style["time_and_place"]}.')
                print("Composition instruction:", still["subject_pose"], still["edit_scope"], lock_text)
                print("I2V background motion draft: Animate only the approved background plate; keep empty product area and all fixed props stable. Camera direction:", m["camera"], "Desired motion:", m["action"], "Hold final composition. Operator must remove any product-motion directions; product composited separately.")
            else:
                print("Still prompt:", still["composition"], still["subject_pose"], still["environment"], still["lighting"], still["edit_scope"], f'Frame {data["campaign"]["ratio"]}. {style["palette"]}; {style["light"]}; {style["look"]}; {style["time_and_place"]}.', lock_text)
                print("I2V motion draft:", m["camera"], m["action"], "Start:", m["start_state"], "End:", m["end_state"])
            print(f'Approved-frame IDs (resolve actual files): {m["first_frame_id"]}, {m["last_frame_id"]}')
        print("Post overlays/audio:", s["post"]["overlay"], "|", s["post"]["audio"])
        print("QC checks:", "; ".join(s["qc"]["checks"]), "| Fallback:", s["fallback"])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    parser.add_argument("--ready", action="store_true", help="strict video-readiness metadata checks; not generation authorization")
    parser.add_argument("--prompts", action="store_true", help="print per-shot human-reviewed prompt briefs")
    args = parser.parse_args()
    try:
        data = load_strict(args.manifest)
        errors = validate(data, args.ready)
    except (OSError, ValueError) as e:
        sys.exit(f"Invalid manifest: {e}")
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        sys.exit(1)
    print("PASS:", "readiness metadata only" if args.ready else "planning schema and timeline only", "— no visual validation or rendering.")
    if args.prompts:
        briefs(data)

if __name__ == "__main__":
    main()

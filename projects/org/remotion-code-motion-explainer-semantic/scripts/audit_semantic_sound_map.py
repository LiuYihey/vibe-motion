#!/usr/bin/env python3
"""Audit clause-level semantic proofs and motion-synchronous sound-event variation."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


GENERIC_VERBS = {
    "appear", "fade", "float", "move", "zoom",
    "出现", "淡入", "漂浮", "移动", "放大",
}
SOUND_DECISIONS = {"sfx", "intentional-silence", "bgm-only"}
ROLES = {"micro", "travel", "process", "result", "impact", "transition", "texture"}
PHASES = {"anticipation", "contact", "travel", "process", "result", "release", "transition"}
SYNC_TYPES = {"onset", "contact", "impact", "peak-speed", "loop-start", "loop-end", "result", "transition"}


def text_value(value: object) -> str:
    return str(value or "").strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    try:
        data = json.loads(args.map.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(json.dumps({"ok": False, "errors": [str(error)], "warnings": []}, ensure_ascii=False, indent=2))
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    fps = data.get("fps")
    total_frames = data.get("totalFrames")
    if not isinstance(fps, (int, float)) or fps <= 0:
        errors.append("fps must be a positive number")
        fps = 30
    if not isinstance(total_frames, int) or total_frames <= 0:
        errors.append("totalFrames must be a positive integer")
        total_frames = 0
    for field in ("project", "version"):
        if not text_value(data.get(field)):
            errors.append(f"missing {field}")

    policy = data.get("repetitionPolicy")
    if not isinstance(policy, dict):
        errors.append("repetitionPolicy must be an object")
        policy = {}
    min_gap = int(policy.get("exactAssetMinGapFrames", round(fps * 8)))
    max_uses = int(policy.get("maxExactAssetUses", 3))
    max_family_share = float(policy.get("maxMajorFamilyShare", 0.55))
    if min_gap < 0 or max_uses < 1 or not 0 < max_family_share <= 1:
        errors.append("repetitionPolicy values are invalid")

    beats = data.get("beats")
    if not isinstance(beats, list) or not beats:
        errors.append("beats must be a non-empty array")
        beats = []
    audio_events = data.get("audioEvents")
    if not isinstance(audio_events, list):
        errors.append("audioEvents must be an array")
        audio_events = []

    beat_by_id: dict[str, dict] = {}
    event_ids_by_beat: dict[str, list[str]] = defaultdict(list)
    previous: dict | None = None
    proof_owners: dict[str, str] = {}

    for index, beat in enumerate(beats):
        label = f"beats[{index}]"
        if not isinstance(beat, dict):
            errors.append(f"{label} must be an object")
            continue
        beat_id = text_value(beat.get("id"))
        if not beat_id or beat_id in beat_by_id:
            errors.append(f"{label} id is missing or duplicated")
            beat_id = beat_id or label
        beat_by_id[beat_id] = beat
        for field in (
            "narration", "semanticIntent", "viewerQuestion", "actor", "dominantVerb",
            "inputState", "mechanism", "mechanismId", "visibleResult", "uniqueVisualProof",
            "handoffToNext", "soundDecision",
        ):
            if not text_value(beat.get(field)):
                errors.append(f"{beat_id}: missing {field}")
        cue_ids = beat.get("cueIds")
        if not isinstance(cue_ids, list) or not cue_ids:
            errors.append(f"{beat_id}: cueIds must be non-empty")
        start = beat.get("startFrame")
        end = beat.get("endFrame")
        if not isinstance(start, int) or not isinstance(end, int) or end <= start:
            errors.append(f"{beat_id}: invalid startFrame/endFrame")
            start, end = 0, 0
        elif start < 0 or (total_frames and end > total_frames):
            errors.append(f"{beat_id}: frame range is outside the composition")
        if text_value(beat.get("dominantVerb")).lower() in GENERIC_VERBS:
            errors.append(f"{beat_id}: dominantVerb is decorative rather than semantic")
        rejected = beat.get("genericSubstitutesRejected")
        if not isinstance(rejected, list) or not rejected:
            errors.append(f"{beat_id}: genericSubstitutesRejected must name at least one rejected shortcut")
        proof = text_value(beat.get("uniqueVisualProof")).lower()
        if proof:
            if proof in proof_owners:
                errors.append(f"{beat_id}: duplicates uniqueVisualProof from {proof_owners[proof]}")
            proof_owners[proof] = beat_id
        if previous and text_value(previous.get("mechanismId")) == text_value(beat.get("mechanismId")):
            if beat.get("continuityReuse") is not True or not text_value(beat.get("reuseJustification")):
                errors.append(
                    f"{previous.get('id')} → {beat_id}: repeated mechanism needs continuityReuse "
                    "and reuseJustification"
                )
        decision = text_value(beat.get("soundDecision"))
        declared_events = beat.get("audioEventIds")
        if decision not in SOUND_DECISIONS:
            errors.append(f"{beat_id}: soundDecision must be one of {sorted(SOUND_DECISIONS)}")
        if decision == "sfx" and (not isinstance(declared_events, list) or not declared_events):
            errors.append(f"{beat_id}: sfx decision requires audioEventIds")
        if decision != "sfx" and not text_value(beat.get("silenceReason")):
            errors.append(f"{beat_id}: non-sfx decision requires silenceReason")
        previous = beat

    seen_event_ids: set[str] = set()
    exact_asset_events: dict[str, list[dict]] = defaultdict(list)
    base_asset_variations: dict[str, set[str]] = defaultdict(set)
    major_families: Counter[str] = Counter()
    major_total = 0

    for index, event in enumerate(audio_events):
        label = f"audioEvents[{index}]"
        if not isinstance(event, dict):
            errors.append(f"{label} must be an object")
            continue
        event_id = text_value(event.get("id"))
        if not event_id or event_id in seen_event_ids:
            errors.append(f"{label} id is missing or duplicated")
            event_id = event_id or label
        seen_event_ids.add(event_id)
        beat_id = text_value(event.get("beatId"))
        beat = beat_by_id.get(beat_id)
        if beat is None:
            errors.append(f"{event_id}: unknown beatId {beat_id or '<empty>'}")
        for field in ("motionTarget", "visibleCause", "motionPhase", "role", "family", "assetId", "variationId", "syncType"):
            if not text_value(event.get(field)):
                errors.append(f"{event_id}: missing {field}")
        frame = event.get("frame")
        if not isinstance(frame, int):
            errors.append(f"{event_id}: frame must be an integer")
        elif beat:
            start = beat.get("startFrame")
            end = beat.get("endFrame")
            if isinstance(start, int) and isinstance(end, int) and not start <= frame < end:
                errors.append(f"{event_id}: frame {frame} is outside beat {beat_id}")
        role = text_value(event.get("role"))
        phase = text_value(event.get("motionPhase"))
        sync_type = text_value(event.get("syncType"))
        if role not in ROLES:
            errors.append(f"{event_id}: role must be one of {sorted(ROLES)}")
        if phase not in PHASES:
            errors.append(f"{event_id}: motionPhase must be one of {sorted(PHASES)}")
        if sync_type not in SYNC_TYPES:
            errors.append(f"{event_id}: syncType must be one of {sorted(SYNC_TYPES)}")
        intensity = event.get("intensity")
        gain = event.get("gainDb")
        if not isinstance(intensity, (int, float)) or not 0 <= intensity <= 1:
            errors.append(f"{event_id}: intensity must be within 0..1")
        if not isinstance(gain, (int, float)) or not -48 <= gain <= 6:
            errors.append(f"{event_id}: gainDb must be within -48..6")
        if event.get("allowMotifRepeat") is True and not text_value(event.get("motifReason")):
            errors.append(f"{event_id}: motif repetition requires motifReason")

        event_ids_by_beat[beat_id].append(event_id)
        asset_id = text_value(event.get("assetId"))
        variation = text_value(event.get("variationId"))
        if asset_id and variation:
            exact_asset_events[f"{asset_id}::{variation}"].append(event)
            base_asset_variations[asset_id].add(variation)
        if event.get("major") is True:
            major_total += 1
            major_families[text_value(event.get("family"))] += 1

    for beat_id, beat in beat_by_id.items():
        declared = beat.get("audioEventIds")
        declared_set = set(map(str, declared)) if isinstance(declared, list) else set()
        actual_set = set(event_ids_by_beat.get(beat_id, []))
        if declared_set != actual_set:
            errors.append(
                f"{beat_id}: audioEventIds do not match mapped events "
                f"(declared={sorted(declared_set)}, actual={sorted(actual_set)})"
            )

    repeated_exact_assets = {}
    for key, rows in exact_asset_events.items():
        ordered = sorted(rows, key=lambda item: int(item.get("frame", 0)))
        repeated_exact_assets[key] = len(ordered)
        non_motif = [row for row in ordered if row.get("allowMotifRepeat") is not True]
        if len(non_motif) > max_uses:
            errors.append(f"{key}: exact asset used {len(non_motif)} times; maximum is {max_uses}")
        for previous_event, current_event in zip(ordered, ordered[1:]):
            if previous_event.get("allowMotifRepeat") is True or current_event.get("allowMotifRepeat") is True:
                continue
            gap = int(current_event.get("frame", 0)) - int(previous_event.get("frame", 0))
            if gap < min_gap:
                errors.append(f"{key}: repeated after {gap} frames; minimum gap is {min_gap}")

    for asset_id, variations in base_asset_variations.items():
        uses = sum(len(rows) for key, rows in exact_asset_events.items() if key.startswith(f"{asset_id}::"))
        if uses >= 3 and len(variations) < 3:
            message = f"{asset_id}: {uses} uses but only {len(variations)} variation(s)"
            (errors if args.strict else warnings).append(message)

    if major_total:
        family, count = major_families.most_common(1)[0]
        share = count / major_total
        if major_total >= 3 and share > max_family_share:
            message = f"major family {family} owns {share:.0%} of major events; limit is {max_family_share:.0%}"
            (errors if args.strict else warnings).append(message)

    review = data.get("review")
    if args.strict:
        if not isinstance(review, dict):
            errors.append("review is required in strict mode")
        else:
            for field in ("semanticApproved", "sfxOnlyAudition", "finalMixAudition", "phoneSpeakerCheck"):
                value = review.get(field)
                if field == "semanticApproved":
                    if value is not True:
                        errors.append("review.semanticApproved must be true")
                elif text_value(value).lower() != "pass":
                    errors.append(f"review.{field} must be pass")
            score = review.get("score")
            if not isinstance(score, (int, float)) or score < 90 or score > 100:
                errors.append("review.score must be within 90..100")

    result = {
        "ok": not errors,
        "beats": len(beats),
        "audioEvents": len(audio_events),
        "uniqueExactAssets": len(exact_asset_events),
        "majorFamilyCounts": dict(major_families),
        "repeatedExactAssets": {key: value for key, value in repeated_exact_assets.items() if value > 1},
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

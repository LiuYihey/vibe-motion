# Semantic motion and sound

Use one shared event model for image and sound. Do not design visuals from keywords and add a
generic effects pack afterward.

## Decode the proposition

For every verified subtitle cue or clause, answer:

1. What does the sentence literally say?
2. What relationship must the viewer understand?
3. Which actor performs the dominant verb?
4. What input state changes?
5. What mechanism makes the change happen?
6. What visible result proves the sentence?
7. Which result can become the next sentence's input?

The visible proof is the acceptance criterion. A label, icon, decorative loop, generic card entrance,
or moving background is not proof.

Generate three candidate representations before choosing a shot:

- literal: show the named object or interface performing the action;
- process: show input, internal reaction, and output;
- spatial metaphor: use a physical system only when it preserves the real relationship.

Choose the candidate that makes causality clearest without narration. Reject attractive metaphors
that change the technical meaning.

## Require one distinct proof per beat

Save `src/data/semantic-motion-sound-map.json`. Each beat must declare:

```json
{
  "id": "M021",
  "cueIds": ["21"],
  "startFrame": 905,
  "endFrame": 970,
  "narration": "系统如何反应",
  "semanticIntent": "show dependent internal reactions",
  "viewerQuestion": "what changes inside the system after data enters",
  "actor": "processing-machine",
  "dominantVerb": "react",
  "inputState": "data packet enters an idle machine",
  "mechanism": "relay closes, gears engage, belt advances, and state lights propagate",
  "mechanismId": "machine-chain-reaction",
  "visibleResult": "processed packet exits with a completed state",
  "uniqueVisualProof": "four machine stages respond in causal order before the output leaves",
  "genericSubstitutesRejected": ["cards fading in", "unlabeled rectangles pulsing"],
  "handoffToNext": "the exiting packet unfolds into the result object",
  "soundDecision": "sfx",
  "audioEventIds": ["s021-relay", "s021-gears", "s021-result"]
}
```

Rules:

- Interpret the proposition, not only the nouns. “System reacts” requires internal dependencies,
  not a box that glows.
- Give spoken verbs visible performers. Split, rotate, and merge require separate actions.
- Show tools and code concretely when they are the subject: readable code, real layer types,
  recognizable controls, and an observable compiled result.
- Treat repeated spoken words as separate cue-locked gestures. Verify collapsed or zero-duration ASR
  words against the waveform.
- Do not let one broad component stand in for several clauses.
- Reusing a persistent mechanism is valid only when its state genuinely advances. Record
  `continuityReuse: true` and `reuseJustification`; changing labels is not continuity.
- Do not repeat an identical `uniqueVisualProof` in adjacent beats.
- Keep the visual world consistent while changing the semantic mechanism. Style continuity is not
  motion repetition.

## Design sound from motion

Choose sound only after motion has a defined cause, material, scale, speed, and result:

```text
visible cause
→ motion phase
→ physical/acoustic character
→ sound family
→ specific asset and variation
→ frame sync and gain
```

| Motion event | Sound direction |
|---|---|
| contact or selection | material-specific tap, click, or soft press |
| fast travel | short sweep matching path length and weight |
| rotation or assembly | servo, ratchet, bearing, magnet, or mechanical texture |
| processing chain | relay, motor, pulse, or filtered rhythmic mechanism |
| split, tear, or fracture | rip, crack, granular break, or separated impacts |
| data or code entry | restrained key, token, scan, or compile sequence |
| visible result | confirmation tone, resolved impact, or tonal bloom |
| camera reveal | quiet spatial pass only when the camera move is perceptible |
| chapter change | musical transition, texture change, or purposeful silence |

Do not assign sound to decorative idle motion. Do not use a whoosh for every entrance, the same click
for unrelated materials, or one impact for every result.

Every audio event must declare:

```json
{
  "id": "s021-relay",
  "beatId": "M021",
  "frame": 916,
  "motionTarget": "processing-machine.relay",
  "visibleCause": "incoming packet closes the first relay",
  "motionPhase": "contact",
  "role": "process",
  "family": "electromechanical-relay",
  "assetId": "relay-light-01",
  "variationId": "short-a",
  "syncType": "contact",
  "intensity": 0.32,
  "gainDb": -20,
  "major": false
}
```

For silent motion, set `soundDecision` to `intentional-silence` and record `silenceReason`.

## Control repetition

- Do not use the same exact asset and variation inside the declared minimum gap.
- Use at least three meaningful variations for a recurring family. Gain changes alone do not create
  a new variation.
- Repeat a motif only for the same persistent object or semantic identity. Set
  `allowMotifRepeat: true` and explain `motifReason`.
- Let a motif evolve with state: lighter on input, denser during processing, resolved on output.
- Prevent one major sound family from dominating the film.
- Keep micro ticks quiet and sparse enough that major causal events retain contrast.

Suggested defaults for a two-minute, 30 fps explainer:

```json
{
  "exactAssetMinGapFrames": 240,
  "maxExactAssetUses": 3,
  "maxMajorFamilyShare": 0.55
}
```

Change these defaults when the format needs it and record the reason.

## Sync and review

- Sync contact and impact to the exact contact frame.
- Start a travel sweep only as early as its attack requires.
- Start and stop loops with the visible mechanism.
- Duck effects that mask consonants. Narration remains the intelligibility authority.
- Change BGM arrangement at narrative turns.

Review gates:

1. Watch muted: every beat proves its sentence.
2. Listen to SFX without BGM: every onset has a visible cause.
3. Watch at quarter speed with waveform: contact, travel, and result align.
4. Run the auditor and inspect duplicate assets and family concentration.
5. Listen to narration plus SFX on phone speakers before restoring BGM.
6. Require at least 90/100 with no missing proof or unexplained major sound.

Run:

```bash
python3 scripts/audit_semantic_sound_map.py \
  src/data/semantic-motion-sound-map.json --strict
```

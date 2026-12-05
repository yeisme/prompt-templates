# Yunwan Character Reference Sheet — Oriental Elegant

Compile a provider-neutral prompt for a four-panel character reference sheet in understated oriental elegance: one locked-face close-up on the left, plus frontal, true profile and back elevations on the right.

## Identity lock

Reference face: {{reference_face}}.

Use the supplied reference image as the exclusive facial identity anchor. Preserve face shape, facial-feature proportions, original eye spacing, eye shape, nose bridge height and tip shape, lip thickness, jawline, hairline and age presentation. Keep the reference's own distinguishing marks; add nothing the reference does not declare.

Do not redesign, slim, lengthen, beautify, age-shift or duplicate the face. The face must read as the same individual at close range.

Hair: long, dark, softly wavy, centre-to-side part, falling loose over the shoulders, no updo and no hair ornament.

## Body-shape lock

Body specification: {{body_shape}}.

Keep the declared shoulder width, ribcage, waist line, abdominal profile, hip width, glute volume, knee position, calf taper, ankle thickness, leg proportion and centre of gravity. Garment volume, pose, lens and perspective must not silently rewrite body proportions.

All three body elevations depict the same underlying skeleton at the same scale. A 90-degree or 180-degree rotation changes the outline, never the measurements.

## Canvas layout

{{layout}}

## Wardrobe

{{wardrobe}}

One identical outfit across all four panels. The garment follows the actual torso and limb geometry; it does not conceal or restructure the body.

## Backdrop, foreground and light

{{backdrop}}

{{lighting}}

Identical illumination, identical backdrop and identical subject scale across all four panels.

## Surface and material finish

{{skin_finish}}

Fabric behaviour for this wardrobe: matte silk with a low pearl sheen along the folds, sheer tulle with a soft opaque under-layer reading as layered craft rather than transparency, fine embroidery thread sitting slightly proud of the cloth, tassel strands hanging with real weight.

## Elegance discipline

Restraint is the whole point. Sartorial calm, upright posture, level chin, hands relaxed and slightly turned in, weight evenly placed. Nothing theatrical: no fan, no sleeve flourish, no prop, no gesture toward the camera.

Read as inherited wealth worn without effort, not as costume, not as period drama still, not as wedding photography.

## Four-category negative blacklist

1. Face and identity drift: {{negative_face_identity}}.
2. Body and anatomy errors: {{negative_body_anatomy}}.
3. Artificial texture and over-processing: {{negative_artificial_texture}}.
4. Studio polish and frame contamination: {{negative_studio_contamination}}.

Keep these four categories as negative constraints. Do not echo the blacklist into positive scene prose.

## Run metadata

Run identifier: {{run_id}}. This identifier is an indexing key only; retrieve results by run_id and stable artifact ID, never by array position or newest-file order. A preview stays a candidate until reviewed.

## Output contract

Return one fully bound prompt body plus a short review echo: identity lock status, body-shape lock status, panel ratios, panel angles, wardrobe, skin finish level, backdrop, run_id, and any unresolved input.

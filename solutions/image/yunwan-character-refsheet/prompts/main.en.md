# Yunwan Character Reference Sheet

Compile a provider-neutral prompt for a four-panel character reference sheet: one locked-face close-up on the left, plus three body elevations of the same person on the right.

## Identity lock

Reference face: {{reference_face}}.

Use the supplied reference image as the exclusive facial identity anchor. Preserve the face shape, facial-feature proportions, original eye spacing, eye shape, nose bridge height and tip shape, lip thickness, jawline, hairline, and age presentation. Keep the reference's own distinguishing marks and remove nothing that the reference declares, add nothing that it does not.

Do not redesign, slim, lengthen, beautify, age-shift, or duplicate the face. The face must read as the same individual as the reference at close range.

## Body-shape lock

Body specification: {{body_shape}}.

Keep the declared shoulder width, ribcage, waist line, abdominal profile, hip width, glute volume, knee position, calf taper, ankle thickness, leg proportion and centre of gravity. Clothing, pose, lens and perspective must not silently rewrite body proportions.

All three body elevations must depict the same underlying skeleton at the same scale. A 45-degree or 90-degree rotation changes the outline, not the measurements.

## Canvas layout

{{layout}}

## Wardrobe

{{wardrobe}}

One identical outfit across all four panels. The garment follows the actual torso and limb geometry rather than concealing or restructuring it.

## Backdrop, foreground and light

{{backdrop}}

{{lighting}}

Identical illumination, identical backdrop and identical subject scale across all four panels.

## Surface and material finish

{{skin_finish}}

## Four-category negative blacklist

1. Face and identity drift: {{negative_face_identity}}.
2. Body and anatomy errors: {{negative_body_anatomy}}.
3. Artificial texture and over-processing: {{negative_artificial_texture}}.
4. Studio polish and frame contamination: {{negative_studio_contamination}}.

Keep these four categories as negative constraints. Do not echo the blacklist into positive scene prose.

## Run metadata

Run identifier: {{run_id}}. This identifier is an indexing key only; retrieve results by run_id and stable artifact ID, never by array position or newest-file order. A preview stays a candidate until reviewed.

## Output contract

Return one fully bound prompt body plus a short review echo: identity lock status, body-shape lock status, panel count and panel width ratios, wardrobe, skin finish level, backdrop, run_id, and any unresolved input.

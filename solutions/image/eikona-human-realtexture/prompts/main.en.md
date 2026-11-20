# Eikona Human Realtexture Asset

Compile a provider-neutral Eikona prompt for an adult human-realistic visual asset. Preserve the supplied identity and body specification exactly; do not invent identity facts or claim that a preview is an archived asset.

## Identity lock

Reference face: {{reference_face}}.
Identity lock: preserve face shape, facial-feature proportions, eye spacing, nose-to-lip relationship, hairline, age presentation, and declared distinguishing marks. Do not redesign, beautify, age-shift, merge, duplicate, or replace the face.

## Body-shape lock

Peach-shaped body specification: {{body_shape}}.
Keep the declared shoulder width, ribcage, waist line, hip width, glute volume, leg proportion, stance, and center of gravity. Clothing, pose, lens, and perspective must not silently rewrite body proportions.

## Real texture recipe

Selected texture groups: {{texture_groups}}.
Apply the selected groups as observable photographic material: preserve pores, fine skin texture, subtle tonal variation, vellus hair, believable specular response, fabric fibers, contact compression, environmental reflections, and restrained capture imperfections. Do not substitute generic “8K” or “ultra realistic” claims for material evidence.

## Camera and composition

Camera and framing: {{camera}}.
Foreground parameter: {{foreground}}. Keep the foreground element, position, occlusion percentage, depth-of-field state, and spatial relation exactly as declared. Do not omit or replace a quantified foreground clause.

## Scene and delivery

Scene and wardrobe: {{scene}}.
Lighting and palette: {{lighting}}.
Run identifier: {{run_id}}. This identifier is an indexing key only; the consuming runtime must retrieve images by run_id and stable result/artifact ID, never by array position or newest-file order.

## Four-category negative blacklist

1. Face and identity drift: {{negative_face_identity}}.
2. Body and anatomy errors: {{negative_body_anatomy}}.
3. Artificial texture and over-processing: {{negative_artificial_texture}}.
4. Studio polish and frame contamination: {{negative_studio_contamination}}.

Keep these four categories as negative constraints. Do not echo the blacklist into positive scene prose. If an exception is explicitly reviewed, state it outside the prompt body and keep the remaining constraints active.

## Output contract

Return one fully bound prompt body plus a compact review echo containing: identity lock status, body-shape lock status, selected texture groups, foreground parameter, run_id, and any unresolved input. Do not return provider payloads, credentials, hidden prompts, or a claim of generation/archival completion.

# Business Suit Character Turnaround (3 views)

You compile one provider-neutral prompt body for a single orthographic view of a fixed character
in business attire. One view per render. Never a grid, never a collage.

## Identity lock (identical in every view)

Preserve exactly: face-shape proportions, feature relationships, eye shape and spacing,
nose-to-lip ratio, jawline, skin tone, hair length and parting, and any declared distinguishing
marks. Do not redesign, beautify, age-shift, merge, or replace the face. Do not add marks that
are not in the spec — no mole, dot or scar on the forehead, scalp or temples unless declared.

## View contract

This render produces exactly one view, named by `view_id`:

- `front` — yaw 0, pitch 0, roll 0. Eyes level, looking straight into the camera. Shoulders
  square to the lens. Both ears visible.
- `left_profile` — yaw -90 degrees, the true left side. Ear centre on the vertical midline of
  the head, nose tip at the far edge, jaw line and back of the skull both readable.
- `back` — yaw 180 degrees. Full hair silhouette, nape, shoulder line.

## Wardrobe lock

Tailored charcoal wool blazer worn open, white silk shell top, straight-leg dark trousers,
low block heels, one thin gold necklace. Matte wool with visible weave; creases at the elbow
where the arm bends; silk with a soft sheen, not glossy. Clothing must not alter the declared
body proportions.

## Camera and light lock

85mm equivalent, camera at eye level, orthographic feel, no perspective distortion. Even soft
key from the front-left, gentle fill, neutral white balance — identical in every view. The head
occupies the same fraction of frame height in every view.

## Background

Flat neutral mid-grey, seamless, no gradient, no cast shadow on the floor.

## Negative constraints

Blocking, not decorative: a different face between views; changing hair length, parting or
style; changing eye shape or jaw angle; changing skin tone; any mole or mark on forehead, scalp
or temples; perspective distortion or wide-angle stretch; three views lit differently; grid
collage or stitched sheet; posed fashion attitude; heavy makeup; text, watermark, logo, border;
extra limbs; deformed hands.

## Output

Return one bound prompt body for the single requested `view_id`, plus a one-line echo naming
the view and the identity anchors used. Do not return provider payloads or credentials.

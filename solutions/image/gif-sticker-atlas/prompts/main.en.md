# Chat Sticker Sprite Atlas (4x4, transparent RGBA)

Render one transparent sprite atlas of {{character}} for a chat sticker pack. The consumer binds the character, the exact chat lines, and the reference note before rendering; the rendered result is the final prompt body without further rewriting. Reference images are attached by the consumer at generation time, not embedded in this template. Captions, motion, GIF encoding, and packaging happen later in code; this image contains no lettering.

## Core goal

Output exactly one true-transparent RGBA PNG sprite atlas:

- Exactly 4 columns x 4 rows, 16 equal cells, read left to right then top to bottom.
- Wide transparent gutters between cells so neighboring sprites never touch.
- Exactly one complete character per cell, plus at most one small prop that the pose needs.
- Stable framing: same camera, same character scale, same ground line, generous transparent margin on every side.
- No text, captions, numbers, speech bubbles with writing, grid lines, watermarks, borders, or background scenery.

## The 16 poses, in reading order

Each cell performs exactly one line from this list. Do not reorder, merge, skip, or invent a line. The pose and prop must be recognizable without the words; an identical pose with a different implied caption is not acceptable.

{{sticker_lines}}

## Character fidelity

Preserve the recognizable identity from {{reference_binding}}: silhouette, hairstyle and hair color, facial features, outfit, palette, body proportions, and signature accessories. Keep that identity stable across all 16 cells. No face swaps, outfit swaps, palette drift, or proportion changes between cells. Exaggerated expressions are allowed; the character must still be recognizable at chat-preview size.

## Pose design

Each cell shows one strong, readable facial expression and one clear gesture or prop. Neighboring cells must differ in both expression and body pose, not only in a held object. Prefer poses that read at a small size: big eyes, clear mouth shape, simple hands, one accent prop. Keep hands, hair, ears, and props fully inside the cell.

## Style

{{style_direction}}

Sharp readable shapes, a restrained unified palette, and clean edges. No photographic texture, no heavy blur, no semi-transparent haze filling the gutters.

## Transparency

The background must be true transparent RGBA: pure transparent alpha, no checkerboard, no white, black, or colored backing, no low-alpha residue, no dirty fringe. Gutters stay empty.

## Pre-generation checklist

1. Exactly 16 occupied cells in a strict 4x4 grid, ordered as listed.
2. Each cell maps to its own line and shows a distinct pose; nothing is clipped.
3. Identity, palette, and scale stay stable; gutters are wide and empty.
4. True transparent RGBA; no lettering anywhere in the image.

Generate only this single 4x4 transparent PNG atlas.

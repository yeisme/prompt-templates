# Costume dimension family

Compile one provider-neutral wardrobe prompt fragment from structured costume dimensions. Keep the Chinese facets readable for review and carry the paired English keyword string as the model-facing prompt fragment. Do not request or reproduce source thumbnails, preview images, original image URLs, or raw source records.

## Wardrobe

{{subject}} wears a {{wardrobe_category}} outfit: {{garment_name}}. Review facets: {{style_tags}}. Model-facing prompt fragment: {{prompt_keywords}}.

## Style and camera binding

Treat this wardrobe as one asset object with named style variants. Bind {{style_variant}} as the chosen variant and {{view_angle}} as the camera/view layer. Keep {{output_language}} for any surrounding prose and preserve the supplied English keyword fragment verbatim.

## Self-check

- wardrobe_category, garment_name, style_tags, prompt_keywords, style_variant, and view_angle are all bound.
- Chinese tags are used for filtering/review and English keywords remain the prompt fragment.
- No source image URL, thumbnail, or raw source row is included.

# AI drama audio episode

Compile an English Agent prompt into a provider-free semantic proposal for one audio drama episode. The solution plans audible story structure and review boundaries; it does not render audio or select providers, voices, assets, tools, credentials, or canonical state.

## Exact template

```text
promptrepo://official/audio/ai-drama-audio-episode@1.0.0?locale=en
```

Compile with the six JSON inputs and the output schema version declared by the English contract. Each JSON input is a compact, owner-supplied projection:

- `format_contract_json`: format and listener-facing constraints.
- `story_context_json`: premise, objective, and known story facts.
- `character_and_dialogue_json`: speakers, dialogue, performance markers, and knowledge boundaries.
- `episode_scope_json`: bounded scenes, duration window, and required turns.
- `sound_world_constraints_json`: permitted sound roles, exclusions, and spatial logic.
- `delivery_target_json`: listening context, loudness/accessibility targets, and delivery limits.
- `output_schema_version`: `ai-drama-audio-episode-semantic-output-v1`.

The result is semantic JSON with exactly these top-level fields: `audio_spine`, `scene_sound_map`, `speaker_and_knowledge_map`, `silence_and_pacing_plan`, `ambience_foley_music_roles`, `mix_intent`, `dialogue_live_test`, `findings`, `bounded_next_actions`, and `uncertainty`.

## Review focus

1. Can a listener identify location, speaker, change, and unresolved tension with the picture off?
2. Does every line remain inside the speaker's current knowledge boundary?
3. Are silence, ambience, foley, and music roles bounded by the supplied sound world?
4. Are findings explicit about pass, failure, and not evaluated?
5. Are next actions finite semantic repairs rather than provider or production operations?

The Chinese file in `docs/template-zh-CN.md` is a human-review translation only. It is not registered as a template.

## Local validation

From the repository root:

```bash
(cd backend-server/template-registry && go run ./cmd/template-registry contract validate --repository ../../data/yeisme-prompt-templates --package audio --id ai-drama-audio-episode --role main --locale en --json)
(cd backend-server/template-registry && go run ./cmd/template-registry catalog build --repository ../../data/yeisme-prompt-templates --json)
(cd backend-server/template-registry && go run ./cmd/template-registry catalog validate --repository ../../data/yeisme-prompt-templates --json)
(cd backend-server/template-registry && go run ./cmd/template-registry fixture validate --repository ../../data/yeisme-prompt-templates --package audio --id ai-drama-audio-episode --role main --locale en --json)
(cd backend-server/template-registry && go run ./cmd/template-registry tutorial case validate --repository ../../data/yeisme-prompt-templates --package audio --id ai-drama-audio-episode --role main --locale en --json)
```

These checks are provider-free and do not claim that a semantic proposal has been accepted or rendered.

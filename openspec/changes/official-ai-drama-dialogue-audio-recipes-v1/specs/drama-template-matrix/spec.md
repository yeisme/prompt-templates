# 做剧模板矩阵

## ADDED Requirements

### Requirement: Dialogue engine must remain semantic-only

The dialogue solution SHALL compile bounded character, scene, knowledge and voice projections into a provider-neutral proposal with voice rules, turn strategy, subtext, information order, knowledge checks, Dialogue Live Test, findings and bounded next actions.

#### Scenario: Knowledge boundary is unresolved

- **WHEN** a supplied character knowledge boundary is incomplete
- **THEN** the proposal SHALL preserve an unresolved finding
- **AND** SHALL not invent a speaker fact or voice asset

### Requirement: Audio episode must support picture-off review

The audio episode solution SHALL plan an audio spine, scene sound map, speaker knowledge map, silence/pacing, sound roles, mix intent, dialogue live test, findings, bounded actions and uncertainty without provider or canonical state.

#### Scenario: Picture-off comprehension cannot be established

- **WHEN** the input lacks an audible location or speaker distinction
- **THEN** the output SHALL identify the missing audible cue
- **AND** SHALL remain a semantic proposal rather than claiming rendered audio

### Requirement: Drama recipes must preserve step outputs and owner boundaries

The official repository SHALL provide reusable recipes for vertical short drama, manga drama, cinematic scene packages, audio drama and brand microdrama. Each recipe SHALL use exact English template refs and real `step_output` bindings, while leaving execution and acceptance to domain owners.

#### Scenario: Upstream result is missing

- **WHEN** a downstream recipe step depends on an unavailable upstream result
- **THEN** the session SHALL remain `needs_step_output`
- **AND** SHALL not treat the compiled upstream prompt as the actual result

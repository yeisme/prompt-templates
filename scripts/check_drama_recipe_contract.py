#!/usr/bin/env python3
"""Check the provider-free DramaRecipeDescriptor projection."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
ROOT = Path(__file__).resolve().parents[1]
CHAIN_STEPS = {
    "drama-proof-slice-manga-v1": ["format", "story", "character", "scene", "storyboard", "review"],
    "drama-proof-slice-vertical-v1": ["format", "story", "character", "dialogue", "scene", "storyboard", "review"],
    "drama-proof-slice-audio-v1": ["format", "story", "character", "dialogue", "audio-episode", "review"],
}
ARTIFACTS = {"format": "format_contract", "story": "story_context", "character": "character_engine_projection", "dialogue": "dialogue_constraints", "scene": "scene_candidate", "storyboard": "storyboard_semantic_plan", "audio-episode": "audio_episode_semantic_plan", "review": "review_candidate"}
OWNERS = {"format": "Auctra", "story": "Auctra", "character": "Auctra", "dialogue": "Auctra", "scene": "Auctra", "storyboard": "Scaena", "audio-episode": "Sonora", "review": "Auctra"}
FORMAT_GATES = {
    "drama-proof-slice-manga-v1": ["format decision", "originality decision", "character context", "accepted scene projection", "panel rhythm", "subtitle/SFX", "screen direction"],
    "drama-proof-slice-vertical-v1": ["format decision", "originality decision", "character context", "accepted scene projection", "character voice", "9:16 readability", "single-shot primary action", "ending hook"],
    "drama-proof-slice-audio-v1": ["format decision", "originality decision", "character context", "speaker knowledge boundary", "picture-off comprehension", "Dialogue Live Test"],
}
def load_contract(ref: str) -> tuple[dict, Path]:
    parsed = urlsplit(ref.replace("promptrepo://", "https://", 1))
    if parsed.netloc != "official" or not parsed.path.startswith("/"):
        raise ValueError(f"non-official ref: {ref}")
    address = parsed.path[1:]
    if "@" not in address:
        raise ValueError(f"ref has no version: {ref}")
    package_path, version = address.rsplit("@", 1)
    if version != "1.0.0":
        raise ValueError(f"ref is not pinned to 1.0.0: {ref}")
    if parse_qs(parsed.query).get("locale") != ["en"]:
        raise ValueError(f"ref locale is not en: {ref}")
    role = parse_qs(parsed.query).get("role", [""])[0]
    contract_name = f"{role}.en.json" if role else "main.en.json"
    contract_path = ROOT / "solutions" / package_path / "contracts" / contract_name
    if not contract_path.exists():
        raise ValueError(f"contract is missing: {contract_path}")
    return json.loads(contract_path.read_text()), contract_path
def check_recipe(recipe_path: Path) -> dict:
    recipe = json.loads(recipe_path.read_text())
    recipe_id = recipe.get("id")
    expected_steps = CHAIN_STEPS.get(recipe_id)
    if expected_steps is None:
        raise ValueError(f"unexpected recipe: {recipe_id}")
    if recipe.get("schema_version") != "promptrepo.recipe.v0.1":
        raise ValueError(f"{recipe_id}: schema_version changed")
    steps = recipe.get("steps")
    if not isinstance(steps, list) or [s.get("id") for s in steps] != expected_steps:
        raise ValueError(f"{recipe_id}: step order does not match the declared chain")
    known_steps: set[str] = set()
    binding_issues: list[str] = []
    refs: list[str] = []
    contracts: list[str] = []
    for step in steps:
        step_id = step["id"]
        if any(dep not in known_steps for dep in step.get("depends_on", [])):
            raise ValueError(f"{recipe_id}/{step_id}: dependency is not a prior step")
        contract, contract_path = load_contract(step["ref"])
        refs.append(step["ref"])
        contracts.append(str(contract_path.relative_to(ROOT)))
        input_names = {item["name"] for item in contract.get("inputs", [])}
        for input_name, binding in step.get("bindings", {}).items():
            if binding.get("kind") != "step_output":
                raise ValueError(f"{recipe_id}/{step_id}/{input_name}: binding is not step_output")
            source = binding.get("ref")
            if source not in known_steps:
                raise ValueError(f"{recipe_id}/{step_id}/{input_name}: source is not a prior step")
            if input_name not in input_names:
                binding_issues.append(f"{step_id}.{input_name} is absent from {contract_path.relative_to(ROOT)}")
        known_steps.add(step_id)
    return {"id": recipe_id, "steps": expected_steps, "refs": refs, "contracts": contracts, "stage_ids": expected_steps, "artifact_kinds": [ARTIFACTS[step] for step in expected_steps], "owners": [OWNERS[step] for step in expected_steps], "format_gates": FORMAT_GATES[recipe_id], "conformance_level": "needs_contract" if binding_issues else "semantic_alignment_only", "binding_issues": binding_issues, "provider_calls": 0, "network": False}
def main() -> int:
    results = [check_recipe(ROOT / "recipes" / f"{recipe_id}.json") for recipe_id in CHAIN_STEPS]
    if any(result["conformance_level"] == "exact" for result in results):
        raise ValueError("unresolved owner/contract semantics were marked exact")
    sys.stdout.write(json.dumps({"status": "pass", "recipes": results, "provider_calls": 0}, ensure_ascii=False, indent=2) + chr(10))
    return 0
if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"FAIL: {exc}" + chr(10))
        raise SystemExit(1)

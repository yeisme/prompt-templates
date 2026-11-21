#!/usr/bin/env python3
"""Run a provider-free pose/costume catalog and compilation smoke."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = Path(os.environ.get("TEMPLATE_REGISTRY_ROOT", "/home/yeshugen/workplace/yeisme-agent/backend-server/template-registry"))
REGISTRY_CMD = ["go", "run", "./cmd/template-registry"]


def run(*args: str, stdin: dict | None = None) -> dict:
    command = REGISTRY_CMD + list(args) + ["--project", str(ROOT), "--json"]
    if stdin is not None:
        command.append("--stdin")
    proc = subprocess.run(
        command,
        cwd=REGISTRY,
        input=json.dumps(stdin) if stdin is not None else None,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"command failed: {args}\n{proc.stdout}\n{proc.stderr}")
    return json.loads(proc.stdout)


def compile_template(ref: str, values: dict[str, str], label: str, tmp: Path) -> tuple[str, dict]:
    created = run("prompt", "session", "create", stdin={"goal": f"{label} provider-free smoke", "ref": ref, "locale": "en"})
    session = created["data"]["id"]
    revision = created["data"]["revision"]
    fields = {f"main.{key}": {"value": value, "kind": "user"} for key, value in values.items()}
    updated = run("prompt", "session", "update", stdin={"session_id": session, "expected_revision": revision, "fields": fields})
    revision = updated["data"]["revision"]
    confirmed = run(
        "prompt", "session", "confirm",
        stdin={
            "session_id": session,
            "expected_revision": revision,
            "goal": True,
            "fields": sorted(fields),
            "decision_ref": f"pose-costume-smoke-{label}",
        },
    )
    revision = confirmed["data"]["revision"]
    compiled = run("prompt", "compile", stdin={"session_id": session, "expected_revision": revision})
    compile_id = compiled["data"]["id"]
    output_name = f".pose-costume-smoke-{label}.txt"
    output = ROOT / output_name
    exported = run("prompt", "export", stdin={"compile_id": compile_id, "output": output_name, "mode": "prompt"})
    text = output.read_text()
    output.unlink(missing_ok=True)
    return text, {"session": session, "compile": compiled["data"], "export": exported["data"]}


def section(text: str, heading: str) -> str:
    marker = f"## {heading}\n\n"
    start = text.index(marker) + len(marker)
    end = text.find("\n## ", start)
    return text[start:] if end < 0 else text[start:end]


def compose_prompt(pose_text: str, costume_text: str, style_variant: str | None = None) -> str:
    parts = [section(pose_text, "Subject and pose"), section(costume_text, "Wardrobe")]
    if style_variant:
        parts.append(f"Style variant: {style_variant}.")
    return " ".join(part.strip() for part in parts)


def main() -> int:
    pose = run("prompt", "list", "--tag", "asset:pose")
    costume = run("prompt", "list", "--tag", "asset:costume")
    pose_ref = "promptrepo://official/image/pose-gallery-full-body@1.0.0?locale=en&kind=template&role=main"
    costume_ref = "promptrepo://official/image/costume-gallery-seasonal@1.0.0?locale=en&kind=template&role=main"
    with tempfile.TemporaryDirectory(prefix="pose-costume-smoke-") as directory:
        tmp = Path(directory)
        pose_text, pose_meta = compile_template(
            pose_ref,
            {"angle": "front", "pose_category": "standing", "pose_code": "P001", "pose_name": "S-curve standing pose", "pose_system": "full-body single-person", "subject": "adult fictional subject", "output_language": "English"},
            "pose",
            tmp,
        )
        costume_text, costume_meta = compile_template(
            costume_ref,
            {"garment_name": "lightweight trench coat and tapered trousers", "output_language": "English", "prompt_keywords": "sand beige trench coat, tapered trousers, leather ankle boots", "style_tags": "春季, 通勤, 米色, 长风衣", "style_variant": "seasonal-default", "subject": "adult fictional subject", "view_angle": "front", "wardrobe_category": "seasonal"},
            "costume",
            tmp,
        )
        style_text, style_meta = compile_template(
            costume_ref,
            {"garment_name": "lightweight trench coat and tapered trousers", "output_language": "English", "prompt_keywords": "sand beige trench coat, tapered trousers, leather ankle boots", "style_tags": "春季, 通勤, 米色, 长风衣", "style_variant": "moonlit ink-wash editorial", "subject": "adult fictional subject", "view_angle": "front", "wardrobe_category": "seasonal"},
            "style",
            tmp,
        )
        conflict_text, conflict_meta = compile_template(
            costume_ref,
            {"garment_name": "historical robe with sports shoes", "output_language": "English", "prompt_keywords": "historical robe, white athletic sneakers", "style_tags": "古装, 运动鞋", "style_variant": "conflict-input", "subject": "adult fictional subject", "view_angle": "front", "wardrobe_category": "historical"},
            "conflict",
            tmp,
        )
        print(json.dumps({
            "pose_catalog": {"documents": pose["data"]["matched"]["documents"], "first": pose["data"]["browse"]["records"][0]["solution"]},
            "costume_catalog": {"documents": costume["data"]["matched"]["documents"], "first": costume["data"]["browse"]["records"][0]["solution"]},
            "pose": {"text": pose_text, "meta": pose_meta},
            "costume": {"text": costume_text, "meta": costume_meta},
            "recipes": {
                "a_pose_only": {
                    "inputs": {"pose_code": "P001", "angle": "front"},
                    "prompt": section(pose_text, "Subject and pose"),
                },
                "b_pose_plus_costume": {
                    "inputs": {"pose_code": "P001", "angle": "front", "costume_id": "costume-gallery-seasonal", "style_variant": "seasonal-default"},
                    "prompt": compose_prompt(pose_text, costume_text),
                },
                "c_pose_costume_style": {
                    "inputs": {"pose_code": "P001", "angle": "front", "costume_id": "costume-gallery-seasonal", "style_variant": "moonlit ink-wash editorial"},
                    "prompt": compose_prompt(pose_text, style_text, "moonlit ink-wash editorial"),
                    "compile": style_meta["compile"],
                },
            },
            "conflict": {"text": conflict_text, "meta": conflict_meta, "compiler_behavior": "compiled_without_conflict_rejection"},
        }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

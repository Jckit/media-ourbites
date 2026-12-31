"""Create an empty episode workspace; never generate story content or approvals."""
import argparse
import json
from pathlib import Path
import re
import stat
import sys


SHARED = {
    "filmcraft_edit": "styles/FILMCRAFT-EDIT.md",
    "filmcraft_picture": "scripts/filmcraft_picture.py",
    "filmcraft_motion": "scripts/filmcraft_motion.py",
    "filmcraft_timeline": "scripts/filmcraft_timeline.py",
    "filmcraft_captions": "scripts/filmcraft_captions.cjs",
    "copywriting_skill": "skills/ourbites-copywriting/SKILL.md",
    "spoken_copy": "styles/SPOKEN-COPY.md",
    "copy_compiler": "scripts/prepare_copy.py",
    "framework": "src/framework",
    "editorial_stage": "src/framework/motion/EditorialStage.tsx",
    "archive_line": "src/framework/motion/ArchiveLine.tsx",
    "document_desk": "src/framework/motion/DocumentDesk.tsx",
    "host": "src/framework/characters/OurbitesPresenter.tsx",
    "presenter_performance": "src/framework/characters/concept-c-observer.ts",
    "legacy_host": "src/OurbitesHost.tsx",
    "characters": "src/CharacterStage.tsx",
    "motion_catalog": "motion-library/catalog.json",
    "visual_contract": "styles/OURBITES-HYBRID-EDITORIAL.md",
    "motion_skill": "skills/ourbites-motion/SKILL.md",
    "production_skill": "skills/ourbites-production/SKILL.md",
    "narrative_guide": "skills/ourbites-creative-director/references/narrative-building-blocks.md",
    "director_skill": "skills/ourbites-creative-director/SKILL.md",
    "viewer_skill": "skills/ourbites-viewer/SKILL.md",
    "documentary_mix": "styles/documentary-mix.json",
    "environment_stage": "src/framework/motion/EnvironmentStage.tsx",
    "caption_template": "styles/captions.json",
    "caption_guide": "styles/REEL-CAPTIONS.md",
    "caption_direction": "src/framework/captions/reel-direction.ts",
    "caption_graphic": "src/framework/captions/CaptionGraphic.tsx",
    "production_checklist": "skills/ourbites-production/references/production-checklist.md",
}
MEDIA = ("assets/originals", "assets/working", "audio", "captions", "renders", "reviews")


def safe_path(root: Path, relative: str) -> Path:
    """Reject existing symlinks/junctions, including broken links, along a target."""
    path = root
    for part in Path(relative).parts:
        if part in ("..", ".") or Path(part).is_absolute():
            raise ValueError(f"Unsafe path: {relative}")
        path = path / part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"Linked/reparse path is not allowed: {path}")
    if not path.resolve().is_relative_to(root):
        raise ValueError(f"Path escapes repository: {relative}")
    return path


def plan_workspace(root: Path, episode_id: str, slug: str) -> dict:
    root = root.resolve(strict=True)
    if not re.fullmatch(r"[0-9]{3}", episode_id) or episode_id == "000":
        raise ValueError("ID must be exactly three ASCII digits, 001–999")
    if len(slug) > 64 or not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", slug):
        raise ValueError("Slug must be 1–64 lowercase letters/digits with single hyphens; start with a letter")
    episode = f"episodes/{episode_id}"
    media = f"out/episodes/{episode_id}"
    for relative in (episode, media):
        if safe_path(root, relative).exists():
            raise ValueError(f"Refusing preexisting output: {relative}")
    optional = {"copywriting_skill", "host", "presenter_performance", "legacy_host"}
    references = {key: path for key, path in SHARED.items()
                  if key not in optional or (root / path).is_file()}
    for reference in references.values():
        if not (root / reference).exists():
            raise ValueError(f"Missing shared reference: {reference}")
    # Local media must inherit the repository's existing broad out/ exclusion.
    if "out/" not in (root / ".gitignore").read_text(encoding="utf-8").splitlines():
        raise ValueError("Repository must ignore out/ before creating working media")
    return {
        "schema_version": 1,
        "episode_id": episode_id,
        "slug": slug,
        "stage": "draft",
        "path_base": "repository-root",
        "character_cast": {"protagonist": None, "real_people": []},
        "planned_inputs": {
            "caption_direction": f"{episode}/caption-direction.json",
            "picture_edit": f"{episode}/edit.json",
            "source_ledger": f"{episode}/RESEARCH-BRIEF.md",
            "episode_manifest": f"{episode}/episode.json",
            "shot_plan": f"{episode}/SHOT-PLAN.md",
            "animation_tickets": f"{episode}/animation-tickets.json",
            "asset_requests": f"{episode}/asset-requirements.json",
            "asset_manifest": f"{episode}/asset-manifest.json",
        },
        "shared_references": references,
        "local_media": {name: f"{media}/{name}" for name in MEDIA},
    }


def production_notes(workspace: dict) -> str:
    episode_id = workspace["episode_id"]
    return f"""# Episode {episode_id}: {workspace['slug']}

Empty draft workspace. Paths in workspace.json are repository-relative.
`planned_inputs` lists future outputs, not files or completed stages.

1. Research: select the business question (human Gate A), then produce
   RESEARCH-BRIEF.md and the sourced claim ledger in episode.json.
2. Apply Ourbites Copywriting if installed and [the spoken copy guide](../../styles/SPOKEN-COPY.md) to the sourced
   answer and three opening pairs. Follow [spoken copy](../../styles/SPOKEN-COPY.md) for narration and
   delivery in episode.json. Compile the read and check the stress words with
   python scripts/prepare_copy.py episodes/{episode_id}/episode.json --out out/episodes/{episode_id}/copy-plan
   Listen to the read with the screen off. Validate/review with pipeline.py
   and obtain human editorial Gate B before locking the edit.
3. Creative Director: use the [narrative guide](../../skills/ourbites-creative-director/references/narrative-building-blocks.md)
   to map Sam's scene jobs to beats in episode.json. Choose short or long.
   At handoff run python scripts/prepare_copy.py episodes/{episode_id}/episode.json --require-narrative --out out/episodes/{episode_id}/director-read
   Review each scene in read.html and carry beat IDs into the shot rows.
   Use the [visual contract](../../styles/OURBITES-HYBRID-EDITORIAL.md)
   with the production/director skills. Pair the opening image with a visible answer.
   Use C editorial documentary. Assign the source, viewpoint, hold,
   object handoff and primary medium per beat. Default to voice-led documentary.
   Set character_cast.protagonist to null. OurbitesPresenter is optional
   for separately directed editions. Check the mix in styles/documentary-mix.json.
   Record the lead medium and first frame of each interval in edit.json. At review
   run python scripts/visual_mix.py episodes/{episode_id}/edit.json --frames N
   with N equal to the actual frame count of the encoded film.
   Use EditorialStage for camera, depth and continuity. Use DocumentDesk only
   when a physical document is relevant. For layered settings use EnvironmentStage.
   Use version 2 tickets with place, lighting, action and handoff in environment
   and three separate depth planes in layers. Check with
   python scripts/validate_animation_tickets.py episodes/{episode_id}/animation-tickets.json --require-environments
   and compare the rendered setting with the plan. Produce SHOT-PLAN.md,
   animation-tickets.json and actual asset requirements. Direction remains
   provisional until Gate B. This generator does not invoke a director.
   The Creative Director decides when the image, voice or caption should lead.
   Plan caption choices with the visible action in each shot row.
4. Assets: record rights, provenance and exact local versions in asset-manifest.json.
   Keep source bytes in assets/originals and derivatives in assets/working.
   No downloader, rights approval or renderer integration is installed by this shell.
5. Motion/narration: reference existing src/framework and character components;
   keep episode facts, geometry and timing in episode-owned inputs. Consult
   motion-library/catalog.json: candidates are not human-accepted recipes.
   Use this episode's selected narration contract and approved playback settings;
   estimated caption timings must remain marked provisional.
   Apply styles/captions.json with python scripts/build_captions.py <word-clock.json>
   using a measured clock in this episode's captions directory. The first draft
   is neutral. The Creative Director reviews the actual take with the rough cut
   and edits beats, units, rows and accents in caption-direction.json beside
   the clock. Follow styles/REEL-CAPTIONS.md. Before production run
   python scripts/build_captions.py <word-clock.json> --require-direction
   and keep the reviewed copy under episodes/{episode_id}/caption-direction.json.
   Record the director's 1x phone review in the live checklist. Pass the original
   words, generated captions.json and template to CaptionGraphic. Check the SRT
   and spoken number reveals at phone size before signing off.
6. Render/review: save working exports, audio, captions and review evidence under
   out/episodes/{episode_id}; inspect actual media before human Gate C.
   Nothing here approves facts, style, rights, likeness or publication.

Track workspace.json, this handoff and real episode-owned inputs when produced.
The existing out/ exclusion keeps local media untracked. Do not commit media,
credentials or private research accidentally. Shared libraries are references;
never copy them into this episode. No placeholder script or claims were created.

Workflow boundaries: #45 owns visual/ticket contracts; #43 owns director invocation
and asset acquisition. Use their current contracts when implemented; these paths
do not claim those stages execute automatically. See ../../WORKFLOW.md and
../../SOP.md for existing production and approval procedures.
"""


def create_workspace(root: Path, episode_id: str, slug: str, dry_run: bool = False) -> dict:
    root = root.resolve(strict=True)
    workspace = plan_workspace(root, episode_id, slug)
    checklist = (root / SHARED["production_checklist"]).read_text(encoding="utf-8")
    if dry_run:
        return workspace
    episode = safe_path(root, f"episodes/{episode_id}")
    media = safe_path(root, f"out/episodes/{episode_id}")
    episode.parent.mkdir(parents=True, exist_ok=True)
    media.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive mkdir reserves the ID against another generator process.
    episode.mkdir()
    try:
        media.mkdir()
    except OSError:
        episode.rmdir()  # Still empty and owned by this invocation; no recursive cleanup.
        raise
    # On an I/O failure, leave partial output for inspection; never overwrite on retry.
    with (episode / "workspace.json").open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(workspace, indent=2) + "\n")
    with (episode / "PRODUCTION.md").open("x", encoding="utf-8", newline="\n") as output:
        output.write(production_notes(workspace) + "\n" + checklist)
    for name in MEDIA:
        (media / name).mkdir(parents=True, exist_ok=True)
    return workspace


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", required=True, dest="episode_id")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--dry-run", action="store_true", help="Validate and print planned paths without writing")
    args = parser.parse_args()
    try:
        workspace = create_workspace(Path(__file__).resolve().parents[1], args.episode_id, args.slug, args.dry_run)
    except (OSError, ValueError) as error:
        print(f"Workspace not created: {error}. Any partial output is retained; nothing is overwritten.", file=sys.stderr)
        return 1
    print(json.dumps({"action": "dry-run" if args.dry_run else "created", "workspace": workspace}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

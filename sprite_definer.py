import argparse
import re
import shutil
from pathlib import Path


PORTRAIT_PATTERN = re.compile(
    r'(\w+)\s*=\s*"(gfx/leaders/[^"\r\n]+?\.png)"',
    re.IGNORECASE,
)


def sprite_name(relative_path):
    """Create a stable, path-unique GFX name for a portrait image."""
    slug = re.sub(r"[^A-Za-z0-9]+", "_", relative_path.removeprefix("gfx/leaders/")).strip("_")
    return "GFX_leader_" + slug


def define_and_replace_sprites(root_dir=".", apply=False):
    root = Path(root_dir).resolve()
    characters_dir = root / "common" / "characters"
    gfx_file = root / "interface" / "eot_leaders.gfx"

    if not characters_dir.is_dir():
        raise FileNotFoundError(f"Characters directory not found: {characters_dir}")

    replacements = {}
    missing_images = set()
    changed_files = {}
    for file_path in sorted(characters_dir.glob("*.txt")):
        original = file_path.read_text(encoding="utf-8-sig")
        matches = list(PORTRAIT_PATTERN.finditer(original))
        updated = original

        for match in reversed(matches):
            field, image_path = match.groups()
            image_file = root / Path(image_path)
            if not image_file.is_file():
                missing_images.add(image_path)
                continue

            name = sprite_name(image_path)
            previous = replacements.get(name)
            if previous is not None and previous != image_path:
                raise ValueError(f"Sprite-name collision: {name}: {previous} vs {image_path}")
            replacements[name] = image_path
            updated = updated[:match.start()] + f'{field}="{name}"' + updated[match.end():]

        if updated != original:
            changed_files[file_path] = updated

    gfx_file.parent.mkdir(parents=True, exist_ok=True)
    gfx_original = gfx_file.read_text(encoding="utf-8-sig") if gfx_file.exists() else "spriteTypes = {\n}\n"
    existing = {
        name: texture
        for name, texture in re.findall(
            r'name\s*=\s*"([^"]+)"\s+texturefile\s*=\s*"([^"]+)"',
            gfx_original,
            re.IGNORECASE,
        )
    }

    new_definitions = []
    for name, image_path in sorted(replacements.items()):
        if name in existing:
            if existing[name].replace("\\", "/") != image_path:
                raise ValueError(
                    f"{name} already exists in {gfx_file} with a different texture: "
                    f"{existing[name]}"
                )
            continue
        new_definitions.append(
            f'    spriteType = {{ name = "{name}" texturefile = "{image_path}" }}'
        )

    gfx_updated = gfx_original
    if new_definitions:
        closing = gfx_updated.rfind("}")
        if closing == -1:
            raise ValueError(f"Malformed sprite definition file: {gfx_file}")
        gfx_updated = gfx_updated[:closing].rstrip() + "\n" + "\n".join(new_definitions) + "\n" + gfx_updated[closing:]

    print(f"Found {len(replacements)} unique portrait images.")
    print(f"Character files requiring changes: {len(changed_files)}")
    print(f"New sprite definitions: {len(new_definitions)}")
    if missing_images:
        print("Missing portrait images (left unchanged):")
        for image_path in sorted(missing_images):
            print(f"  - {image_path}")

    if not apply:
        print("Dry run only. Re-run with --apply to write changes.")
        return

    # Back up all affected files before writing any changes.
    files_to_write = {**changed_files}
    if gfx_updated != gfx_original:
        files_to_write[gfx_file] = gfx_updated

    for file_path in files_to_write:
        backup = file_path.with_suffix(file_path.suffix + ".bak")
        if file_path.exists() and not backup.exists():
            shutil.copy2(file_path, backup)

    for file_path, updated in files_to_write.items():
        file_path.write_text(updated, encoding="utf-8-sig")

    print(f"Applied changes to {len(files_to_write)} files. Backups use the .bak extension.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate unique HOI4 leader portrait sprites.")
    parser.add_argument("--root", default=".", help="Root directory of the HOI4 mod.")
    parser.add_argument("--apply", action="store_true", help="Write changes. Without this flag, perform a dry run.")
    args = parser.parse_args()
    define_and_replace_sprites(root_dir=args.root, apply=args.apply)

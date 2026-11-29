from pathlib import Path

import yaml


MANIFEST_DIR = Path(__file__).resolve().parent.parent / "manifests"
REQUIRED_FIELDS = ("apiVersion", "kind", "metadata")


def find_images(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "image" and isinstance(item, str):
                yield item
            else:
                yield from find_images(item)
    elif isinstance(value, list):
        for item in value:
            yield from find_images(item)


def validate_file(path: Path) -> list[str]:
    errors = []

    try:
        with path.open(encoding="utf-8") as file:
            documents = yaml.safe_load_all(file)

            for number, document in enumerate(documents, start=1):
                if document is None:
                    continue

                for field in REQUIRED_FIELDS:
                    if field not in document:
                        errors.append(f"document {number}: missing '{field}'")

                metadata = document.get("metadata")
                if isinstance(metadata, dict) and not metadata.get("name"):
                    errors.append(f"document {number}: missing 'metadata.name'")

                for image in find_images(document):
                    if image.endswith(":latest"):
                        errors.append(
                            f"document {number}: image '{image}' uses the latest tag"
                        )

    except yaml.YAMLError as error:
        errors.append(f"invalid YAML: {error}")

    return errors


def main() -> int:
    files = sorted(MANIFEST_DIR.glob("*.yaml"))

    if not files:
        print(f"No YAML files found in {MANIFEST_DIR}")
        return 1

    error_count = 0

    for path in files:
        errors = validate_file(path)

        if errors:
            for error in errors:
                print(f"ERROR {path.name}: {error}")
                error_count += 1
        else:
            print(f"OK    {path.name}")

    print(f"\nChecked {len(files)} files; found {error_count} issue(s).")
    return 1 if error_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
from pathlib import Path
import sys

from build_github_release_apk import patch_dex


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: patch_dex_endpoint.py <classes.dex> <new-url>")
        return 2

    target = Path(sys.argv[1])
    new_url = sys.argv[2].encode("ascii")
    patched = patch_dex(target.read_bytes(), new_url)
    target.write_bytes(patched)
    print(f"patched {target} -> {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

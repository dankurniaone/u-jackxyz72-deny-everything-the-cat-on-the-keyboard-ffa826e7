import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))

    written = []
    seen = set()
    for out_dir in candidates:
        if not out_dir or out_dir in seen:
            continue
        seen.add(out_dir)
        try:
            os.makedirs(out_dir, exist_ok=True)
            dest = os.path.join(out_dir, "entry.png")
            shutil.copyfile(source, dest)
            size = os.path.getsize(dest)
            print("wrote " + dest + " (" + str(size) + " bytes)")
            written.append(dest)
        except Exception as exc:
            print("skip " + out_dir + ": " + str(exc))

    if not written:
        # Last resort for odd sandboxes: put a copy next to this script.
        # The source file is already there, so this only helps when the
        # script folder is writable but every output folder was not.
        try:
            fallback = os.path.join(here, "output_entry.png")
            shutil.copyfile(source, fallback)
            size = os.path.getsize(fallback)
            print("wrote " + fallback + " (" + str(size) + " bytes)")
            written.append(fallback)
        except Exception as exc:
            print("skip fallback beside script: " + str(exc))

    if not written:
        raise SystemExit(
            "could not write entry.png anywhere; checked MAKEFUN_OUTPUT_DIR, "
            "/output, ./output, and the script folder"
        )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check Git index blob sizes; no changes to repository or Git LFS."""
import subprocess
import sys

MIB = 1024 * 1024

def run(*args, data=None):
    return subprocess.run(args, input=data, stdout=subprocess.PIPE, check=True).stdout

def main():
    entries = run("git", "ls-files", "--stage", "-z").split(b"\0")
    files = {}
    for entry in entries:
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        mode, oid, stage = meta.split()
        if mode == b"160000":  # submodule
            continue
        if stage != b"0":
            print("ERROR: unresolved index entry:", path.decode(errors="replace"))
            return 2
        files.setdefault(oid, []).append(path)
    if not files:
        print("No indexed files. Run git add first.")
        return 0
    ids = list(files)
    rows = run("git", "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)", data=b"\n".join(ids)+b"\n").splitlines()
    failed = False
    for row in rows:
        fields = row.split()
        if len(fields) != 3 or fields[1] != b"blob":
            print("ERROR: cannot inspect object", row.decode(errors="replace"))
            return 2
        oid, _, raw_size = fields
        size = int(raw_size)
        if size > 50 * MIB:
            level = "ERROR" if size > 100 * MIB else "WARN"
            failed |= size > 100 * MIB
            for path in files[oid]:
                print(f"{level}: {size/MIB:.2f} MiB  {path.decode(errors='replace')}")
    print(f"Checked {sum(map(len, files.values()))} indexed files. {'FAIL' if failed else 'OK'}")
    return int(failed)

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (subprocess.CalledProcessError, OSError) as exc:
        print(f"Git inspection failed: {exc}", file=sys.stderr)
        sys.exit(2)

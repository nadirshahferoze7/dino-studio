"""Verify the pre-handoff tracked snapshot using Git and the Python standard library."""
import argparse, hashlib, json, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--snapshot", action="store_true", help="Verify Git objects at recorded commit, not current working files")
args = ap.parse_args()
inv = json.loads((root/"docs/handoff-inventory.json").read_text())
def digest(data):
    return hashlib.sha1(("blob "+str(len(data))+"\0").encode()+data).hexdigest()
fail=[]; total=0
for item in inv["files"]:
    path=item["path"]
    try:
        if args.snapshot:
            data=subprocess.check_output(["git","show",inv["baselineCommit"]+":"+path],cwd=root)
        elif item["mode"]=="120000":
            data=str((root/path).readlink()).encode()
        else:
            data=(root/path).read_bytes()
        if len(data)!=item["bytes"] or digest(data)!=item["gitBlob"]:
            fail.append(path)
        total+=len(data)
    except (OSError,subprocess.CalledProcessError) as e:
        fail.append(path+": "+str(e))
print(f"Checked {len(inv['files'])} files / {total} bytes against {inv['baselineCommit']}")
if fail:
    print("MISSING OR DIFFERENT:",*fail,sep="\n");sys.exit(1)
print("All recorded Git blob identities match.")
print("Run tools/recover_archives.py --verify-only for full original archive SHA-256 checks.")

"""Run a script of this skill on another machine over ssh: copy the skill and the film folder there, run at low priority, copy the results back.
The host is one ssh name in ~/.config/launch-film/host or LAUNCH_HOST; without it everything runs on this machine."""
import hashlib, multiprocessing, os, shlex, subprocess, sys, threading
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = "video-gen/launch-film"                                             # our own folder on the other side; nothing outside it is touched


def far_host():
    f = Path.home() / ".config/launch-film/host"; return os.environ.get("LAUNCH_HOST") or (f.read_text().strip() if f.exists() else "")


def waits(name):
    """the name under which a file from another folder waits beside the film; two of them can both be called film.mp4"""
    return f".outside-{hashlib.sha256(str(name).encode()).hexdigest()[:6]}-{Path(name).name}"


def beside(d, name):
    """the file that a brief names: sent along from the user's machine, in the film folder, or anywhere on this machine"""
    return next((p for p in (Path(d) / waits(name), Path(d) / str(name), Path(str(name)).expanduser()) if p.is_file()), None)


def leave():
    """for a worker process: end when the main program is gone, also when it was killed; no browser stays behind"""
    threading.Thread(target=lambda: (multiprocessing.parent_process().join(), os._exit(1)), daemon=True).start()


def far(host, script, argv, d, extra=()):
    """d: the film folder; extra: [(file here, its name in the folder there)]"""
    ssh = ["ssh", "-o", "BatchMode=yes", "-o", "ServerAliveInterval=30", host]; quiet = ["rsync", "-az", "--info=NONE"]; run = lambda *c: subprocess.run(c, check=True); home = f"films/{hashlib.sha256(str(d.parent).encode()).hexdigest()[:8]}"; there = f"{host}:{ROOT}/{home}/{d.name}/"   # one place for each parent folder: two films called "acme" never mix
    if subprocess.run([*ssh, f"mkdir -p {ROOT}/bin {ROOT}/{home}/{shlex.quote(d.name)} {ROOT}/tmp && test -x {ROOT}/bin/uv"]).returncode: run(*quiet, "-L", subprocess.run(["which", "uv"], capture_output=True, text=True).stdout.strip(), f"{host}:{ROOT}/bin/uv")
    d.mkdir(parents=True, exist_ok=True); run(*quiet, "--delete", "--exclude=__pycache__", f"{HERE}/", f"{host}:{ROOT}/skill/")
    run(*quiet, "-L", "--delete", "--exclude=.env*", "--exclude=.git", "--exclude=.cache", "--exclude=.parts-*", "--exclude=film*.mp4", "--exclude=draft*.mp4", "--exclude=source.*", *(f"--exclude=/{name}" for _, name in extra), f"{d}/", there)      # keys never leave this machine; a file that is not named any more goes away there
    for f, name in extra: run(*quiet, "-L", str(f), there + name)
    env = f"export LAUNCH_HOST= UV_CACHE_DIR=$HOME/{ROOT}/cache/uv PLAYWRIGHT_BROWSERS_PATH=$HOME/{ROOT}/cache/browsers XDG_CACHE_HOME=$HOME/{ROOT}/cache HF_HOME=$HOME/{ROOT}/cache/hf TMPDIR=$HOME/{ROOT}/tmp PYTHONUNBUFFERED=1; cd {ROOT}/{home}"
    job = f"{env} && exec 3<&0 && {{ nice -n 19 ../../bin/uv run -q --script ../../skill/{script} {' '.join(shlex.quote(str(x)) for x in argv)} </dev/null & j=$!; (read -r x <&3; kill 0) >/dev/null 2>&1 & w=$!; wait $j; r=$?; kill $w 2>/dev/null; exit $r; }}"
    with subprocess.Popen([*ssh, "sh -c " + shlex.quote(job)], stdin=subprocess.PIPE) as p: r = p.wait()                       # the open pipe is a sign of life: when this program is stopped, the job there stops too, with all that it started
    run(*quiet, "--update", *(f"--exclude=/{p.relative_to(d)}" for p in d.rglob("*") if p.is_symlink()), "--exclude=.cache", "--exclude=.parts-*", "--exclude=source.*", "--exclude=.outside-*", there, f"{d}/"); return r

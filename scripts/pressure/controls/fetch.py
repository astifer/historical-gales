"""Download and verify only the inputs to this study, or check an existing cache."""

from pathlib import Path
import subprocess, json, hashlib

Path("raw").mkdir(exist_ok=True)
for name, info in json.loads(
    Path(__file__).with_name("sources.json").read_text()
).items():
    dst = Path("raw") / name
    if not dst.exists():
        part = dst.with_suffix(dst.suffix + ".download")
        cmd = [
            "curl",
            "--fail",
            "--location",
            "--retry",
            "2",
            "--max-time",
            "300",
            "--max-filesize",
            str(info["bytes"]),
        ]
        if "range" in info:
            cmd += ["--range", info["range"]]
        subprocess.run(cmd + [info["url"], "--output", str(part)], check=True)
        if hashlib.sha256(part.read_bytes()).hexdigest() != info["sha256"]:
            raise ValueError(name + " source differs from study version")
        part.replace(dst)
    if hashlib.sha256(dst.read_bytes()).hexdigest() != info["sha256"]:
        raise ValueError(name + " has changed")
    print("Verified", name)

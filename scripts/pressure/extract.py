"""Extract all named observations of both vessels from annual ISPD v4.7."""

import csv, io, tarfile, sys, hashlib
from collections import Counter
import h5py
from marine_clock import hhmm_minute

src = sys.argv[1]
with open(src, "rb") as f:
    assert (
        hashlib.sha256(f.read()).hexdigest()
        == "1342240b4c414ffa60746a8decf426ffcb06ba18ea499a50817367608e224156"
    )
n = 0
counts = Counter()
with tarfile.open(src, "r|gz") as z, open("pressure.csv", "w", newline="") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow("ship date minute lat lon slp obsno seconds".split())
    for m in z:
        if not m.name.endswith(".h5"):
            continue
        n += 1
        with h5py.File(io.BytesIO(z.extractfile(m).read()), "r") as f:
            a = f["Data/SpatialTemporalLocation/SpatialTemporalLocation"][:]
            inds = [
                i
                for i, s in enumerate(a["Observation ID"])
                if s.strip() in (b"Corwin", b"Rodgers")
            ]
            if not inds:
                continue
            b = f["Data/Observations/Observations"][:]
            for i in inds:
                p, q = a[i], b[i]
                assert (p[0], p[1]) == (q[0], q[1])
                ts = p[0].decode().strip()
                y, mo, d, h, mi, sec = map(int, list(p)[3:9])
                assert ts == f"{y:04d}{mo:02d}{d:02d}{h:02d}{mi:02d}", (ts, h, mi)
                name = p[2].decode().strip()
                counts[name, mi, sec] += 1
                w.writerow(
                    [
                        name,
                        ts[:8],
                        hhmm_minute(ts[8:12]),
                        round(float(p[13]) * 100),
                        round(float(p[14]) * 100) % 36000,
                        round(float(q[2]) * 10),
                        p[1].decode().strip(),
                        sec,
                    ]
                )
print(n, counts)

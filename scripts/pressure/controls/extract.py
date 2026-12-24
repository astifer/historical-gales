"""Extract ship records from a year of ISPD, retaining time components."""

from collections import Counter
import csv, h5py, io, tarfile
from pathlib import Path
import sys, calendar


def extract(year, allowed):
    nfiles = 0
    counts = Counter()
    with tarfile.open(f"raw/{year}.tar.gz", "r|gz") as z, open(
        f"raw/{year}.csv", "w", newline=""
    ) as out:
        w = csv.writer(out)
        w.writerow("ship date minute lat lon slp obsno seconds".split())
        for m in z:
            if not m.name.endswith(".h5"):
                continue
            nfiles += 1
            with h5py.File(io.BytesIO(z.extractfile(m).read()), "r") as f:
                a = f["Data/SpatialTemporalLocation/SpatialTemporalLocation"][:]
                inds = [
                    i
                    for i, s in enumerate(a["Observation ID"])
                    if s.strip().decode("latin1") in allowed
                ]
                if not inds:
                    continue
                b = f["Data/Observations/Observations"][:]
                for i in inds:
                    p, q = a[i], b[i]
                    assert (p[0], p[1]) == (q[0], q[1])
                    ts = p[0].decode().strip()
                    y, mo, d, h, mi, sec = map(int, list(p)[3:9])
                    assert ts == f"{y:04d}{mo:02d}{d:02d}{h:02d}{mi:02d}"
                    name = p[2].decode().strip()
                    counts[name] += 1
                    w.writerow(
                        [
                            name,
                            ts[:8],
                            h * 60 + mi,
                            round(float(p[13]) * 100),
                            round(float(p[14]) * 100) % 36000,
                            round(float(q[2]) * 10),
                            p[1].decode().strip(),
                            sec,
                        ]
                    )
    assert nfiles == 24 * (365 + calendar.isleap(year))
    print(year, nfiles, counts)


if __name__ == "__main__":
    from inventory import identify

    year = int(sys.argv[1])
    allowed = identify(Path(f"raw/{year}.part").read_bytes(), year)
    if year == 1880:
        allowed["Yukon"] = 0
    print("allowed", allowed, flush=True)
    extract(year, allowed)

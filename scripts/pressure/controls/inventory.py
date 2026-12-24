import gzip, re, tarfile
from collections import Counter


def months(data, year):
    hits = []
    for m in re.finditer(rb"IMMA1_R3\.0\.0T_%d-(\d\d)\.gz" % year, data):
        i = m.start()
        h = tarfile.TarInfo.frombuf(data[i : i + 512], "ascii", "strict")
        hits.append(int(m[1]))
        yield gzip.decompress(data[i + 512 : i + 512 + h.size]).decode(
            "latin1"
        ).splitlines()
    assert hits == list(range(1, 13))


def identify(data, year):
    r = Counter()
    for month in months(data, year):
        for l in month:
            if l[118:121] == "710":
                r[l[34:43].strip()] += 1
    return r

# Reproduce the 1881 pressure comparison

[Study and corrections](../../docs/pressure.md) · [Raw input manifest](sources.json) · [Data dictionary](../../data/README.md)

Use Python 3.11+ with assertions enabled. The website uses checked-in results and needs no network. Run the following from the repository root to rebuild the annual results in a separate directory. The six inputs total about 172 MB. The downloader needs curl with HTTP range support. It can also verify cached files in the working directory.

```sh
python3 -m pip install h5py
mkdir -p build/pressure
cd build/pressure
code=../../scripts/pressure
cp "$code/sources.json" .
python3 "$code/fetch.py"
python3 "$code/extract.py" 1881.tar.gz
python3 "$code/checks.py" > analysis.log
python3 "$code/shore.py" > shore.log
python3 "$code/validate.py"
cmp pairs.csv ../../data/pressure_links.csv
for f in pressure_check rodgers shore_windows shore_controls; do cmp "$f.csv" "../../data/$f.csv"; done
```

The extraction reads the complete ISPD year. The checks run the four-way comparison, pressure comparison, missing field and duplicate diagnostics. The legacy clock code in checks.py reproduces the earlier mistake solely to measure its effect. The current [July script](july.py) runs from the weather directory of the [offline archive](../../docs/logbook-dates.zip) where it is named audit.py. The tests compare both code copies and rerun the archived calculation.

To check the manuscripts and releases in the same working directory, run the following. The release comparison fetches two additional byte ranges of about 7.5 MB each. Add `--scans` to the manuscript command to download the JPEGs. Check the SHA-256 values against the supplied scan manifest when fetching fresh images.

```sh
python3 "$code/manuscripts/manuscript_check.py" .
python3 "$code/releases/verify_releases.py" --inputs . --cache . --out .
for f in collision_audit manuscript_links rodgers_collision; do cmp "$f.csv" "$code/manuscripts/$f.csv"; done
```

The [manuscript report](manuscripts/README.md), [release report](releases/README.md) and [other ships](controls/README.md) include methods and outputs. The comparison ships use a separate directory with its own raw/ cache. Follow that report to rebuild the control sample for 1880, 1881 and 1884. Its three years and snapshots total about 611 MB before extraction.

The shore test uses CA-042165 and the two identified Rodgers pages. It reports every complete three-time window within June, including the original comparison, in shore_windows.csv. The neighboring dates in shore_controls.csv test how well this result transfers. The calibration files provide a separate sensitivity check. The measured differences and candidate links are our derived results. No script changes upstream records.

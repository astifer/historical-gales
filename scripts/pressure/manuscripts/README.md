# What the logbooks say

Two consecutive pairs of images from the *Rodgers* show why it matters to inspect the paper before removing repeated timestamps. Both pairs produce 24 collisions each in the revised Old Weather data and in ISPD v4.7. Only the first pair shows the same weather table twice.

## One page photographed twice, then two days with the same date

[Image 14](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0014_1.jpg) and [image 15](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0015_1.jpg) both say Thursday, June 9, 1881. The handwriting, marginal notes and [weather table on 14](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0014_0.jpg) repeat on [15](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0015_0.jpg). The JPEGs have different hashes. Their EXIF DateTimeOriginal fields are one second apart, 06:28:32 and 06:28:33 on June 22, 2012. Old Weather [flagged the duplicate](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/scripts/dump_events/Rodgers.out#L155-L179). Both series survive with identical time, position and pressure for all 24 hours.

[Image 16](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0016_1.jpg) says Friday, June 10. [Image 17](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0017_1.jpg) says Saturday, June 10. Friday was the 10th, and the next page says Sunday the 12th. Old Weather [identified June 11 as the likely Saturday](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/scripts/dump_events/Rodgers.out#L194-L211). Yet [the revised date table](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Rodgers/dates.qc#L27-L36) assigns June 10 to both weather leaves.

At 01:00 ship time [image 16](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0016_0.jpg) reads 30.18 inHg with an attached thermometer at 58 °F. [Image 17](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0017_0.jpg) reads 30.14 inHg at 60 °F. Both land at 09:00 UTC on June 10, with corrected pressures of 1018.6 and 1017.1 hPa. In ISPD the two pressures differ at [all 24 paired times](rodgers_collision.csv). All 24 corresponding times one day later are empty for this ship. This is a strong candidate for review. We kept the archived dates throughout.

## The 21 two-day differences come from two spreads

Each image pair has a weather table on the left and the dated account on the right. The date in the heading refers to ship time. The two-day comparison uses UTC dates from ICOADS R3.0.0T and ISPD v4.7.

* **Rodgers, 20 links.** The [weather table](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0018_0.jpg) faces [Sunday, June 12](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0018_1.jpg). The [next heading](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0019_1.jpg) is Monday, June 13. Old Weather changed the weather leaf from June 10 to June 12. With eight hours added, 13 linked observations fall on June 12 UTC and seven on June 13. The officer's notes also mention a falling barometer in the afternoon.
* **Corwin, one link.** The [noon entry](https://oldweather.s3.amazonaws.com/ow3/USS%20Corwin/Corwin_1881/pics2%20358_0.jpg) faces [Monday, September 5](https://oldweather.s3.amazonaws.com/ow3/USS%20Corwin/Corwin_1881/pics2%20358_1.jpg). The adjacent headings are [Saturday the 3rd](https://oldweather.s3.amazonaws.com/ow3/USS%20Corwin/Corwin_1881/pics2%20357_1.jpg) and [Tuesday the 6th](https://oldweather.s3.amazonaws.com/ow3/USS%20Corwin/Corwin_1881/pics2%20359_1.jpg). The images leave the reason for the missing Sunday open. [Old Weather](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Corwin/dates.qc#L249-L256) changed the weather leaf from September 3 to September 5. At noon, 29.72 inHg and 54 °F reproduce 1006.0 hPa. The recorded position is consistent with the handwritten 67°50′ N, 166°13′ W. The linked UID CZN9UU is dated September 3 at 23:00 UTC in ICOADS and September 5 at 23:00 UTC in ISPD.

The revised dates agree with both headings. The 21 links are repeated measurements on two spreads and provide only two heading checks. The earlier date for each weather leaf matches the preceding heading. These examples alone cannot establish how the older dates were assigned.

## The August minima

| UID | Handwritten heading and ship hour | Reading and attached thermometer | Recalculated | ICOADS UTC | ISPD UTC |
|---|---|---|---:|---|---|
| Corwin CZN8MI | [Thursday, August 4](https://oldweather.s3.amazonaws.com/ow3/USS%20Corwin/Corwin_1881/pics2%20327_1.jpg), 05:00 | [29.00 inHg, 60 °F](https://oldweather.s3.amazonaws.com/ow3/USS%20Corwin/Corwin_1881/pics2%20327_0.jpg) | 981.217 hPa | Aug 3 17:00 | Aug 4 17:00 |
| Rodgers CZN91G | [Sunday, August 14](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0081_1.jpg), 17:00 | [29.16 inHg, 59 °F](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0081_0.jpg) | 986.362 hPa | Aug 14 04:00 | Aug 15 04:00 |

**The Corwin minimum needs a warning.** The faint 05:00 entry appears to read 29.00. The 04:00 and 06:00 entries both read 29.50, corresponding to 998.1 and 998.3 hPa. An isolated fall and recovery of about 17 hPa deserves independent scrutiny. The calculation verifies a possible reading of the handwriting. It cannot establish whether the pressure actually fell that far. These examples illustrate archive dates, without identifying a storm.

## All 145 repeated ship times in the revised records

We counted distinct ship and UTC timestamp combinations with more than one complete record. Each had exactly two records. The [row-level audit](collision_audit.csv) verifies that both positions and both pressures at every such time occur in ISPD. The labels below describe observed patterns. Some explanations remain tentative.

| Ship and images | Times | Evidence |
|---|---:|---|
| Corwin 243–244 and Rodgers 14–15 | 35 | Repeated weather images, with 11 and 24 identical pairs of time, position and pressure. |
| Rodgers 16–17 | 24 | Friday and Saturday both bear June 10, with different pressures throughout. |
| Rodgers 27–28 | 24 | Tuesday the 21st, then Wednesday with the final digit overwritten, then Thursday the 23rd. The [event transcript](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/scripts/dump_events/Rodgers.out#L320-L347) gives June 22. The [revised table](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Rodgers/dates.qc#L53-L58) gives both June 21. All 24 pressures differ. |
| Corwin 362–364 | 24 | Two different weather tables carry September 9 in the revised data. The right half of 363 and left half of 364 are blank. The right half of 364 says September 10. The pairing of the second table remains uncertain. |
| Rodgers 50–52 | 24 | Three consecutive headings, July 14–16. On leaf 51 the recorded longitude reaches 180°. In weather-row order the converted time goes from 23:00 on July 15 back to 00:00 on July 15. The resulting times overlap those of adjacent leaves. The log does not establish the crew's timekeeping convention from these headings alone. |
| Both ships, two rows on the same weather leaf | 13 | Each pair lies close to 157.5° W or 172.5° W, consistent with rounding longitude to whole-hour offsets. Two pairs end at 172.51° W, too close to resolve the precise boundary from published coordinates. |
| Rodgers 31 | 1 | At 17:00 UTC on June 25 the weather and narrative halves each supply a different pressure. |

## Reproduce and inspect

Run [manuscript_check.py](manuscript_check.py) with the main comparison's input directory containing pairs.csv, pressure.csv, imma.part, Corwin.new and Rodgers.new. The script uses the Python standard library and writes its tables to the current directory.

```sh
python3 manuscript_check.py .
python3 manuscript_check.py . --scans
```

The second command downloads missing JPEGs and adds SHA-256 hashes to the [scan manifest](scan_manifest.csv). It contains both halves of 24 spreads. Inspect each image directly to review the manual readings. For example, ImageMagick displays the capture times with `magick identify -format '%f %[EXIF:DateTimeOriginal]\n' R140.jpg R150.jpg`.

For the [23 selected readings](manuscript_links.csv), we used the attached thermometer, temperature correction, inch conversion and latitude correction in [Old Weather's Corwin code](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Corwin/to_imma.perl#L164-L223), [Rodgers code](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Rodgers/to_imma.perl#L133-L193) and [IMMA library](https://github.com/oldweather/IMMA/blob/be54ffb031c3919e138ce0fc5684a0abdf992eb7/Perl/MarineOb/lmrlib.pm). We used the archived latitude rounded to 0.01° and longitude-based UTC conversion. All 23 pressures agree to 0.1 hPa. The archive values were available during reading. This is a consistency check on a targeted sample. It supplies no independent meteorological validation or estimate of the overall transcription error rate.

The Old Weather event lists for [Corwin](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/scripts/dump_events/Corwin.out) and [Rodgers](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/scripts/dump_events/Rodgers.out) map page IDs to scan URLs. We inspected Old Weather image copies. The NARA catalogue references are [Corwin](https://catalog.archives.gov/id/23701717) and [Rodgers](https://catalog.archives.gov/id/23665858). We did not compare separate archival masters.

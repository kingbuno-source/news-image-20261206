# METHODOLOGY — news-image-20261206 (v1, morning)

Built Sunday 6 December 2026, ~08:00–09:00 WAT (07:00–08:00 UTC).
The day is still developing; this is v1. An evening v2 before the
Dec 8 00:00 UTC close can swap in final numbers (see "Still developing").

## Lead list (all verified against live reporting this morning)

Winner-study layout: consensus shortlist, hero slot for #1 with key
numbers in the scene, stat strip under the masthead, WHY IT MATTERS
under every lead, legible at 300px.

1. **GAZA — hero.** Israel says it killed Hamas military chief Nafez
   Sabih in an overnight strike on a Gaza City flat; 3 killed, 9
   wounded. Sabih is the fifth commander of the Al-Qassam Brigades
   killed since the war began (predecessor Mohammed Odeh killed in
   May); his identity had been kept secret for 6+ months.
   Sources: Al Jazeera, Times of Israel, Haaretz, Ynet, AP/The Hindu.
   First reported: Sunday morning, Dec 6.
2. **HORMUZ.** Iran's IRGC says five tankers were hit by explosions
   and caught fire in the eastern Strait of Hormuz while moving crude
   via an unauthorised route. UKMTO confirmed three vessels struck off
   Fujairah, one by an unknown projectile at 04:56 GMT Saturday; its
   fire was put out and crew safe. AP could not independently verify
   Iran's account — the image says so ("Iran's account is unverified").
   Sources: Times of Israel, Gulf News, Geo, TBS, Daily Mirror.
   First reported: Saturday evening, Dec 5.
3. **REKO DIQ, PAKISTAN.** Baloch separatists (BLF claimed it) stormed
   Barrick's Reko Diq copper-gold mine camp on Friday night and took
   hostages. Eight killed: 1 Australian, 2 South Africans, 5
   Pakistanis (incl. 1 soldier); 7 attackers killed; 950–1,000+
   rescued; Barrick suspended all operations. Sources: Al Jazeera
   (updated 2026-12-06T00:16Z), CNN, Reuters/Kathmandu Post, Arab News.
   Attack began Friday night; the operation ended and final numbers
   landed Saturday night, Dec 5.
4. **FORT HOOD, USA.** Nidal Hasan executed by a 14-soldier firing
   squad on Saturday Dec 5, pronounced dead 13:17 CST — the first US
   military execution since 1961 and the first by firing squad since
   1945. He killed 13 people at Fort Hood in 2009. ~55 witnesses.
   Sources: AP, Al Jazeera, WSJ, Straits Times.
   First reported: Saturday Dec 5 (afternoon US time).
5. **FUJIAN, CHINA.** 26 killed in the Jikeng tunnel fire: a truck
   tyre caught fire ~23:50 Friday, trapping a bus of ~40 and 58
   vehicles; 22 died at the scene, 4 more in hospital; 10 hurt;
   5 detained. World's deadliest road tunnel fire in years.
   Sources: CCTV/Xinhua via Dawn, Japan Times, NHK, CGTN.
   First reported: Saturday Dec 5.

ALSO strip: Gambia votes with marbles (Barrow seeks a third term,
results due today); US jobs fell 6,000 in November, unemployment
4.0%; UK spy chief: 600,000+ Russian troops killed in Ukraine;
Australia's under-16 social-media ban hits 1.5m accounts; market
collapse kills 3 in Malang, Indonesia.

## DATE CHECK

Only lead 1 (Gaza) was first reported on Dec 6 itself. Leads 2–5
were first reported on Saturday Dec 5 — but all four broke AFTER the
Dec 5 entry was built (morning, ~07:00–08:00 UTC Dec 5) and all four
lead every Dec 6 front page and roundup (Horizon, Jist, SimpleLife,
Manila Times). This follows the Dec 5 entry's own judgment call
(F-16/Bolton first reported Dec 4, carried on Dec 5). The image dates
nothing falsely: every number is the final reported figure as of this
morning, and the Hormuz claim is explicitly hedged as unverified.

## Still developing — for the evening v2

- Gambia election results (due today; Barrow vs Darboe).
- Hormuz: vessel identities, casualties, oil-price reaction, any US
  response; whether UKMTO's incidents link to the IRGC's five tankers.
- Reko Diq: victim names, Barrick's next statement, Pakistan's
  security response.
- Gaza: Hamas confirmation (or denial) of Sabih's death, ceasefire
  fallout, Israel's government deadline (today, Dec 6).
- US jobs detail and market reaction; any Dec 6-afternoon breaking news.

## Build notes

- `build_frontpage.py` (Python 3 + Pillow, no network) draws the
  1024×1024 front page deterministically; revised 5 times in-session
  (font fix, stat-strip rework, hero rework, lead-card rework,
  tally-line fix). Visually verified at full size and at 300px.
- `main.ts` (Node stdlib only) validates the PNG (magic, IHDR,
  IEND, 1 MiB cap, 1024 cap, 8-bit RGB(A)) and copies it to the
  output directory; revised once in-session. Both runs write
  identical bytes (sha256 verified).
- `entry.png`: 1024×1024, 171,226 bytes (under the 1 MiB cap).
- Kit: news-image-20261206 kit downloaded Dec 6, 2026 (bundle
  1f29b77e41084fcce46f3c39586e9f0ce27b89ae0064cd9ffdddfced1cf2c407).
- Anchor: `makefun anchor 7e8204772f44d3a4dc4a4529c8ce6742b06feed5
  round 34580016` (kit init, before the first code write).
- Wallet: 5NjgRPhFqpNLEvzwxt5JEUHV5ET2gtvZf1EoXd9LGZhu (same as Dec 3–5).
# CHECK_REPORT: Pogled v odlomek (DVŽ 2 site)

Generated 11. 12. 2026, 13:50:54 (Ljubljana time) by `node src/check.mjs`.
Served from a GitHub-Pages-like subpath: `http://127.0.0.1:PORT/pogled-v-odlomek/` (localhost only). Headless Chrome via CDP. Phone = 390×844 (touch, mobile), PC = 1440×900.

## Summary
- Passage views: **76 / 76 pass** (19 passages × phone/PC × light/dark, 14 checks each).
- Site-wide checks: **33 / 33 pass**.

Checks per view: the passage switch landed on the right passage (via chip / next-gradivo button), image loaded, text rendered, theme applied, no horizontal scroll, face box ≥ 90 % on screen, the passage panel / timer / navigation / icons don't touch the face box (manifest `faces`), panel and timer don't overlap each other or the icons / navigation, timer fully on screen, no console errors or failed requests. "(info)" lines are not failures.

## Site-wide checks
| Result | Check | Note |
|---|---|---|
| PASS | no root-absolute paths in index.html (Pages subpath safe) |  |
| PASS | no external resources (works offline, no tracking) |  |
| PASS | all image files referenced by data.js exist |  |
| PASS | 19 passages in data.js | 19 |
| PASS | .nojekyll present (Pages serves files as-is) |  |
| PASS | phone: first visit follows the device (OS dark -> dark) | dark |
| PASS | phone: onboarding tour opens on the first visit |  |
| PASS | phone: tour steps through to the end with Naprej | 8 steps |
| PASS | phone: theme choice survives a reload (OS dark, chose light) | after toggle light, after reload light |
| PASS | phone: tour does not reopen after it was seen |  |
| PASS | phone: "Potek molitve" panel opens and closes |  |
| PASS | phone: newest gradivo opens by default |  |
| PASS | phone: no console errors / bad requests (theme+tour run) |  |
| PASS | phone light: timer keeps running across all 19 switches | 29:59 -> 29:36 |
| PASS | phone light: list opens and jumps to a passage |  |
| PASS | phone light: theme still light after reload |  |
| PASS | phone dark: timer keeps running across all 19 switches | 29:59 -> 29:36 |
| PASS | phone dark: list opens and jumps to a passage |  |
| PASS | phone dark: theme still dark after reload |  |
| PASS | pc: first visit follows the device (OS dark -> dark) | dark |
| PASS | pc: onboarding tour opens on the first visit |  |
| PASS | pc: tour steps through to the end with Naprej | 8 steps |
| PASS | pc: theme choice survives a reload (OS dark, chose light) | after toggle light, after reload light |
| PASS | pc: tour does not reopen after it was seen |  |
| PASS | pc: "Potek molitve" panel opens and closes |  |
| PASS | pc: newest gradivo opens by default |  |
| PASS | pc: no console errors / bad requests (theme+tour run) |  |
| PASS | pc light: timer keeps running across all 19 switches | 29:59 -> 29:36 |
| PASS | pc light: list opens and jumps to a passage |  |
| PASS | pc light: theme still light after reload |  |
| PASS | pc dark: timer keeps running across all 19 switches | 29:59 -> 29:36 |
| PASS | pc dark: list opens and jumps to a passage |  |
| PASS | pc dark: theme still dark after reload |  |

## Per passage
| View | Passage | Result | Notes | Screenshot |
|---|---|---|---|---|
| phone light | ps-121 | PASS | (info) panel overlaps 62% of the subject box | shots/check/phone_light_01_ps-121.jpg |
| phone light | ps-126 | PASS | (info) panel overlaps 42% of the subject box | shots/check/phone_light_02_ps-126.jpg |
| phone light | ps-131 | PASS |  | shots/check/phone_light_03_ps-131.jpg |
| phone light | ef-1-3-14 | PASS | (info) panel overlaps 58% of the subject box | shots/check/phone_light_04_ef-1-3-14.jpg |
| phone light | ef-3-14-21 | PASS | (info) panel overlaps 57% of the subject box | shots/check/phone_light_05_ef-3-14-21.jpg |
| phone light | flp-3-7-16 | PASS | (info) panel overlaps 48% of the subject box | shots/check/phone_light_06_flp-3-7-16.jpg |
| phone light | kol-1-9-23 | PASS | (info) panel overlaps 55% of the subject box | shots/check/phone_light_07_kol-1-9-23.jpg |
| phone light | iz-6-1-8 | PASS |  | shots/check/phone_light_08_iz-6-1-8.jpg |
| phone light | lk-9-57-62 | PASS |  | shots/check/phone_light_09_lk-9-57-62.jpg |
| phone light | lk-14-25-33 | PASS |  | shots/check/phone_light_10_lk-14-25-33.jpg |
| phone light | mt-1-1-17 | PASS |  | shots/check/phone_light_11_mt-1-1-17.jpg |
| phone light | lk-1-5-25 | PASS | (info) panel overlaps 50% of the subject box | shots/check/phone_light_12_lk-1-5-25.jpg |
| phone light | lk-1-26-38 | PASS | (info) panel overlaps 47% of the subject box | shots/check/phone_light_13_lk-1-26-38.jpg |
| phone light | iz-7-10-14 | PASS | (info) panel overlaps 36% of the subject box | shots/check/phone_light_14_iz-7-10-14.jpg |
| phone light | mt-1-18-25 | PASS | (info) panel overlaps 52% of the subject box | shots/check/phone_light_15_mt-1-18-25.jpg |
| phone light | lk-1-39-45 | PASS | (info) panel overlaps 52% of the subject box | shots/check/phone_light_16_lk-1-39-45.jpg |
| phone light | lk-1-46-56 | PASS | (info) panel overlaps 56% of the subject box | shots/check/phone_light_17_lk-1-46-56.jpg |
| phone light | iz-11-1-9 | PASS | (info) panel overlaps 50% of the subject box | shots/check/phone_light_18_iz-11-1-9.jpg |
| phone light | lk-1-57-66 | PASS | (info) panel overlaps 53% of the subject box | shots/check/phone_light_19_lk-1-57-66.jpg |
| phone dark | ps-121 | PASS | (info) panel overlaps 62% of the subject box | shots/check/phone_dark_01_ps-121.jpg |
| phone dark | ps-126 | PASS | (info) panel overlaps 42% of the subject box | shots/check/phone_dark_02_ps-126.jpg |
| phone dark | ps-131 | PASS |  | shots/check/phone_dark_03_ps-131.jpg |
| phone dark | ef-1-3-14 | PASS | (info) panel overlaps 58% of the subject box | shots/check/phone_dark_04_ef-1-3-14.jpg |
| phone dark | ef-3-14-21 | PASS | (info) panel overlaps 57% of the subject box | shots/check/phone_dark_05_ef-3-14-21.jpg |
| phone dark | flp-3-7-16 | PASS | (info) panel overlaps 48% of the subject box | shots/check/phone_dark_06_flp-3-7-16.jpg |
| phone dark | kol-1-9-23 | PASS | (info) panel overlaps 55% of the subject box | shots/check/phone_dark_07_kol-1-9-23.jpg |
| phone dark | iz-6-1-8 | PASS |  | shots/check/phone_dark_08_iz-6-1-8.jpg |
| phone dark | lk-9-57-62 | PASS |  | shots/check/phone_dark_09_lk-9-57-62.jpg |
| phone dark | lk-14-25-33 | PASS |  | shots/check/phone_dark_10_lk-14-25-33.jpg |
| phone dark | mt-1-1-17 | PASS |  | shots/check/phone_dark_11_mt-1-1-17.jpg |
| phone dark | lk-1-5-25 | PASS | (info) panel overlaps 50% of the subject box | shots/check/phone_dark_12_lk-1-5-25.jpg |
| phone dark | lk-1-26-38 | PASS | (info) panel overlaps 47% of the subject box | shots/check/phone_dark_13_lk-1-26-38.jpg |
| phone dark | iz-7-10-14 | PASS | (info) panel overlaps 36% of the subject box | shots/check/phone_dark_14_iz-7-10-14.jpg |
| phone dark | mt-1-18-25 | PASS | (info) panel overlaps 52% of the subject box | shots/check/phone_dark_15_mt-1-18-25.jpg |
| phone dark | lk-1-39-45 | PASS | (info) panel overlaps 52% of the subject box | shots/check/phone_dark_16_lk-1-39-45.jpg |
| phone dark | lk-1-46-56 | PASS | (info) panel overlaps 56% of the subject box | shots/check/phone_dark_17_lk-1-46-56.jpg |
| phone dark | iz-11-1-9 | PASS | (info) panel overlaps 50% of the subject box | shots/check/phone_dark_18_iz-11-1-9.jpg |
| phone dark | lk-1-57-66 | PASS | (info) panel overlaps 53% of the subject box | shots/check/phone_dark_19_lk-1-57-66.jpg |
| pc light | ps-121 | PASS |  | shots/check/pc_light_01_ps-121.jpg |
| pc light | ps-126 | PASS |  | shots/check/pc_light_02_ps-126.jpg |
| pc light | ps-131 | PASS |  | shots/check/pc_light_03_ps-131.jpg |
| pc light | ef-1-3-14 | PASS |  | shots/check/pc_light_04_ef-1-3-14.jpg |
| pc light | ef-3-14-21 | PASS |  | shots/check/pc_light_05_ef-3-14-21.jpg |
| pc light | flp-3-7-16 | PASS |  | shots/check/pc_light_06_flp-3-7-16.jpg |
| pc light | kol-1-9-23 | PASS |  | shots/check/pc_light_07_kol-1-9-23.jpg |
| pc light | iz-6-1-8 | PASS |  | shots/check/pc_light_08_iz-6-1-8.jpg |
| pc light | lk-9-57-62 | PASS |  | shots/check/pc_light_09_lk-9-57-62.jpg |
| pc light | lk-14-25-33 | PASS |  | shots/check/pc_light_10_lk-14-25-33.jpg |
| pc light | mt-1-1-17 | PASS |  | shots/check/pc_light_11_mt-1-1-17.jpg |
| pc light | lk-1-5-25 | PASS |  | shots/check/pc_light_12_lk-1-5-25.jpg |
| pc light | lk-1-26-38 | PASS |  | shots/check/pc_light_13_lk-1-26-38.jpg |
| pc light | iz-7-10-14 | PASS | (info) panel overlaps 13% of the subject box | shots/check/pc_light_14_iz-7-10-14.jpg |
| pc light | mt-1-18-25 | PASS |  | shots/check/pc_light_15_mt-1-18-25.jpg |
| pc light | lk-1-39-45 | PASS |  | shots/check/pc_light_16_lk-1-39-45.jpg |
| pc light | lk-1-46-56 | PASS |  | shots/check/pc_light_17_lk-1-46-56.jpg |
| pc light | iz-11-1-9 | PASS |  | shots/check/pc_light_18_iz-11-1-9.jpg |
| pc light | lk-1-57-66 | PASS |  | shots/check/pc_light_19_lk-1-57-66.jpg |
| pc dark | ps-121 | PASS |  | shots/check/pc_dark_01_ps-121.jpg |
| pc dark | ps-126 | PASS |  | shots/check/pc_dark_02_ps-126.jpg |
| pc dark | ps-131 | PASS |  | shots/check/pc_dark_03_ps-131.jpg |
| pc dark | ef-1-3-14 | PASS |  | shots/check/pc_dark_04_ef-1-3-14.jpg |
| pc dark | ef-3-14-21 | PASS |  | shots/check/pc_dark_05_ef-3-14-21.jpg |
| pc dark | flp-3-7-16 | PASS |  | shots/check/pc_dark_06_flp-3-7-16.jpg |
| pc dark | kol-1-9-23 | PASS |  | shots/check/pc_dark_07_kol-1-9-23.jpg |
| pc dark | iz-6-1-8 | PASS |  | shots/check/pc_dark_08_iz-6-1-8.jpg |
| pc dark | lk-9-57-62 | PASS |  | shots/check/pc_dark_09_lk-9-57-62.jpg |
| pc dark | lk-14-25-33 | PASS |  | shots/check/pc_dark_10_lk-14-25-33.jpg |
| pc dark | mt-1-1-17 | PASS |  | shots/check/pc_dark_11_mt-1-1-17.jpg |
| pc dark | lk-1-5-25 | PASS |  | shots/check/pc_dark_12_lk-1-5-25.jpg |
| pc dark | lk-1-26-38 | PASS |  | shots/check/pc_dark_13_lk-1-26-38.jpg |
| pc dark | iz-7-10-14 | PASS | (info) panel overlaps 13% of the subject box | shots/check/pc_dark_14_iz-7-10-14.jpg |
| pc dark | mt-1-18-25 | PASS |  | shots/check/pc_dark_15_mt-1-18-25.jpg |
| pc dark | lk-1-39-45 | PASS |  | shots/check/pc_dark_16_lk-1-39-45.jpg |
| pc dark | lk-1-46-56 | PASS |  | shots/check/pc_dark_17_lk-1-46-56.jpg |
| pc dark | iz-11-1-9 | PASS |  | shots/check/pc_dark_18_iz-11-1-9.jpg |
| pc dark | lk-1-57-66 | PASS |  | shots/check/pc_dark_19_lk-1-57-66.jpg |

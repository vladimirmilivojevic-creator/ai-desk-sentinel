# Lovac: studija na sirem univerzumu (2026-12-27)

Univerzumi: stocks 72 instrumenata (2020-12-28 do 2026-12-24); crypto 414 instrumenata (2020-09-10 do 2026-12-26); alts 571 instrumenata (2020-09-10 do 2026-12-26); commodities 19 instrumenata (2020-12-28 do 2026-12-24).
Testova: 240 (rang-porodice x horizonti x noge, dogadjaji x horizonti x noge), FDR 10% preko svih. Trosak 0.23% po krugu (strogo 0.50%). Mera = prosecan neto prinos ODABRANE grupe minus prosek univerzuma; nepreklapajuci periodi; t preko perioda.
Status: kandidat 6, nagovestaj 12, odbaceno 212, premalo 10.

Izvedivost: kolone 'izvedivo' su isti test samo na simbolima koje Liquid ima SADA (pristrasno prema preziveloj listi); kandidat mora da bude pozitivan i tamo (t >= 1).

Ogranicenja (cita se pre brojeva): nema stopova u testu; ulaz je otvaranje sledece svece, a uzivo se ulazi sat-dva kasnije. Zato jedino 'potvrdjen' (posle prolaska unapred) ima ikakvu tezinu.
- stocks: spisak je prema SADASNJOJ listi Liquid-a (preziveli i popularni), pa su istorijski rezultati verovatno prelepi.
- crypto: clanstvo je point-in-time (prvih 40 po prometu na dan, ukljucuje i kasnije ugasene kovanice), ali se trguje samo kovanicama koje Liquid sada ima; podaci su Binance spot, ne Liquid; uzivo se ulazi sat-dva posle otvaranja dnevne svece (dodato 0.10% troska).
- alts: tanje knjige i veci skokovi nego kod velikih kovanica (dodato 0.20% troska); mnoge kovanice nemaju HL trziste, pa se trguje samo delom studiranog skupa; skokovi su cesto vesti (listing, partnerstvo) koje podaci cene i obima ne mogu da predvide, pa je pitanje samo da li se posle prvog skoka isplati pratiti ili obrnuto; podaci su Binance spot, ne Liquid.
- commodities: Yahoo futures serije NISU ispravljene za zamenu ugovora (skokovi pri roll-u), pa je rezultat zasumljen i dodato je 0.15% troska; platinum, paladijum i aluminijum nisu u studiji (Yahoo nema obim).

## Svi testovi, poredjani po t

| pravilo | n | neto % | medijana % | bez najboljeg % | t | p | t prvi deo | t zadnji deo | zadnjih 270 d % | strogi trosak % | izvedivo n | izvedivo neto % | izvedivo t | FDR | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crypto:BRK20:2w:short | 161 | 3.1559 | 3.4346 | 3.0134 | 5.93 | 0.0 | 3.6 | 5.01 | 5.1571 | 2.8859 | 137 | 0.9556 | 1.51 | da | kandidat |
| crypto:LOWVOL:2w:short | 158 | 3.675 | 3.435 | 3.4797 | 5.24 | 0.0 | 2.94 | 4.85 | 9.373 | 3.405 | 134 | 0.2463 | 0.28 | da | nagovestaj |
| crypto:BRK20:1w:short | 323 | 1.4739 | 1.6363 | 1.3974 | 5.17 | 0.0 | 3.4 | 4.24 | 2.3499 | 1.2039 | 275 | 0.6101 | 1.92 | da | kandidat |
| crypto:BRK20:4w:short | 80 | 5.1263 | 4.3084 | 4.6721 | 4.43 | 1e-05 | 2.05 | 4.97 | 9.3799 | 4.8563 | 67 | 1.7464 | 1.21 | da | kandidat |
| alts:SPIKE_UP:3d:short | 323 | 1.9183 | 2.8208 | 1.8101 | 3.99 | 7e-05 | 4.76 | 1.11 | 5.5514 | 1.6483 | 0 | None | None | da | kandidat |
| crypto:SPIKE_DN:14d:short | 70 | 10.5112 | 12.4854 | 9.5629 | 3.95 | 8e-05 | 1.56 | 5.12 | 20.4559 | 10.2412 | 20 | 7.5352 | 2.39 | da | kandidat |
| crypto:LOWVOL:1w:short | 318 | 1.4679 | 1.5841 | 1.3997 | 3.79 | 0.00015 | 1.82 | 4.48 | 3.9229 | 1.1979 | 270 | -0.0451 | -0.11 | da | nagovestaj |
| crypto:SPIKE_DN:28d:short | 37 | 18.0021 | 22.4138 | 16.5694 | 3.45 | 0.00056 | 1.83 | 4.15 | 24.0881 | 17.7321 | 8 | -7.3042 | -0.59 | da | nagovestaj |
| alts:SPIKE_UP:7d:short | 321 | 2.0922 | 3.6983 | 1.9631 | 3.41 | 0.00065 | 2.49 | 2.32 | 7.468 | 1.8222 | 0 | None | None | da | kandidat |
| crypto:LOWVOL:4w:short | 78 | 4.739 | 5.1876 | 4.2649 | 3.3 | 0.00097 | 1.33 | 4.37 | 13.7685 | 4.469 | 66 | -0.3365 | -0.18 | da | nagovestaj |
| crypto:BRK20:2w:long | 161 | 1.6614 | 1.1878 | 1.4339 | 2.92 | 0.0035 | 2.69 | 1.23 | 0.3438 | 1.3914 | 137 | 0.5495 | 0.73 | da | nagovestaj |
| alts:LOWVOL:4w:long | 78 | 2.139 | 1.0016 | 1.7566 | 2.91 | 0.00361 | 2.5 | 1.59 | -0.4717 | 1.869 | 0 | None | None | da | nagovestaj |
| crypto:LOWVOL:2w:long | 158 | 1.2705 | 1.628 | 1.1593 | 2.8 | 0.00511 | 0.84 | 4.14 | 2.5292 | 1.0005 | 134 | -0.2648 | -0.5 | da | nagovestaj |
| stocks:SPIKE_UP:10d:long | 96 | 5.0057 | 0.8848 | 3.8082 | 2.77 | 0.00561 | 2.13 | 1.74 | -1.5915 | 4.7357 | - | - | - | da | nagovestaj |
| crypto:SPIKE_DN:7d:short | 130 | 4.9949 | 6.3693 | 4.4797 | 2.49 | 0.01277 | 0.82 | 2.7 | 10.0489 | 4.7249 | 35 | 0.2729 | 0.07 | da | nagovestaj |
| crypto:LOWVOL:4w:long | 78 | 2.9209 | 4.3158 | 2.6037 | 2.37 | 0.01779 | 0.55 | 4.39 | 3.5724 | 2.6509 | 66 | 0.2951 | 0.28 | da | nagovestaj |
| alts:SPIKE_DN:7d:short | 275 | 2.7985 | 6.1425 | 2.521 | 2.2 | 0.02781 | 0.63 | 3.5 | 6.8049 | 2.5285 | 0 | None | None | ne | nagovestaj |
| crypto:LOWVOL:1w:long | 318 | 0.5311 | 0.5916 | 0.4494 | 1.97 | 0.04884 | 0.86 | 2.21 | 0.8113 | 0.2611 | 270 | -0.307 | -0.96 | ne | nagovestaj |
| alts:LOWVOL:4w:short | 78 | 1.883 | 1.7912 | 1.637 | 1.91 | 0.05613 | 0.23 | 3.51 | 3.2108 | 1.613 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:7d:short | 221 | 1.8714 | 3.0381 | 1.6838 | 1.89 | 0.05876 | -0.04 | 3.83 | 4.6908 | 1.6014 | 106 | -0.092 | -0.06 | ne | odbaceno |
| alts:SPIKE_UP:14d:short | 160 | 2.2289 | 6.2136 | 2.0119 | 1.66 | 0.09691 | 2.03 | 0.22 | 6.1178 | 1.9589 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:7d:short | 110 | 3.2869 | 3.315 | 2.6804 | 1.64 | 0.10101 | 1.95 | 0.37 | 14.9575 | 3.0169 | 56 | -3.3515 | -1.58 | ne | odbaceno |
| crypto:VOLUP:4w:short | 80 | 1.5222 | 1.0824 | 1.1872 | 1.49 | 0.13622 | 0.96 | 1.39 | 1.2835 | 1.2522 | 67 | 1.0376 | 0.7 | ne | odbaceno |
| commodities:SPIKE_UP:5d:short | 68 | 0.7247 | 1.0268 | 0.5893 | 1.47 | 0.14156 | 0.98 | 1.1 | 0.2748 | 0.4547 | 0 | None | None | ne | odbaceno |
| alts:LOWVOL:2w:long | 158 | 0.6393 | 0.4301 | 0.3763 | 1.45 | 0.14706 | 0.83 | 1.65 | 0.1652 | 0.3693 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:2w:short | 145 | 0.7982 | 1.2938 | 0.6261 | 1.43 | 0.15272 | 0.3 | 2.0 | 1.0958 | 0.5282 | 107 | 1.1802 | 2.14 | ne | odbaceno |
| alts:LOWVOL:2w:short | 158 | 0.7537 | 1.1122 | 0.6294 | 1.39 | 0.16453 | -0.23 | 2.95 | 1.3742 | 0.4837 | 0 | None | None | ne | odbaceno |
| crypto:HIGH52:2w:short | 145 | 0.7677 | 0.5782 | 0.6036 | 1.37 | 0.17069 | 0.72 | 1.28 | 1.136 | 0.4977 | 107 | 0.5998 | 0.9 | ne | odbaceno |
| crypto:MOM12_1:4w:short | 72 | 1.5142 | 3.1999 | 1.2447 | 1.3 | 0.1936 | 0.21 | 2.52 | 3.8286 | 1.2442 | 51 | 1.4757 | 1.23 | ne | odbaceno |
| stocks:MOM12_1:4w:long | 64 | 1.3491 | 0.35 | 0.9338 | 1.29 | 0.19705 | 0.64 | 1.13 | -0.4246 | 1.0791 | - | - | - | ne | odbaceno |
| crypto:SPIKE_UP:14d:short | 110 | 1.978 | 2.1995 | 1.4672 | 1.18 | 0.238 | -0.1 | 2.02 | 3.0738 | 1.708 | 48 | -2.7314 | -0.98 | ne | odbaceno |
| crypto:ATTN:2w:short | 159 | 0.561 | 0.0704 | 0.4241 | 1.12 | 0.26271 | 0.34 | 1.91 | -0.0186 | 0.291 | 134 | 0.0068 | 0.01 | ne | odbaceno |
| crypto:VOLUP:2w:short | 161 | 0.5901 | 1.0214 | 0.4159 | 1.09 | 0.27571 | 0.93 | 0.57 | 2.7029 | 0.3201 | 137 | -0.9516 | -1.18 | ne | odbaceno |
| stocks:SPIKE_DN:5d:short | 178 | 0.6043 | 1.3461 | 0.3859 | 1.08 | 0.28014 | 0.45 | 1.25 | -0.3853 | 0.3343 | - | - | - | ne | odbaceno |
| crypto:BRK20:1w:long | 323 | 0.3955 | 0.3721 | 0.254 | 1.07 | 0.28462 | 0.89 | 0.59 | -0.668 | 0.1255 | 275 | 0.0953 | 0.23 | ne | odbaceno |
| alts:HIGH_BRK:14d:short | 79 | 2.8413 | 2.3398 | 2.079 | 1.04 | 0.29834 | 0.17 | 1.26 | 7.7721 | 2.5713 | 0 | None | None | ne | odbaceno |
| stocks:MOM12_1:2w:long | 129 | 0.4893 | 0.4195 | 0.3406 | 1.02 | 0.30773 | 0.56 | 0.84 | 0.3911 | 0.2193 | - | - | - | ne | odbaceno |
| crypto:HIGH52:2w:long | 145 | 0.5856 | 0.4797 | 0.3797 | 1.02 | 0.30773 | 0.92 | 0.45 | -0.9421 | 0.3156 | 107 | -0.1863 | -0.27 | ne | odbaceno |
| crypto:HIGH52:4w:short | 72 | 1.2653 | 2.3369 | 0.9543 | 1.02 | 0.30773 | 0.12 | 1.92 | 4.1755 | 0.9953 | 51 | 2.0572 | 1.64 | ne | odbaceno |
| commodities:SPIKE_DN:20d:short | 16 | 1.5855 | 2.1969 | 0.8201 | 0.96 | None | 0.29 | 1.7 | 4.9055 | 1.3155 | 0 | None | None | ne | premalo |
| alts:LOWVOL:1w:short | 318 | 0.245 | 0.4072 | 0.2018 | 0.93 | 0.35237 | -1.47 | 3.62 | 1.3971 | -0.025 | 0 | None | None | ne | odbaceno |
| alts:BRK20:4w:short | 80 | 0.9071 | 0.0093 | 0.3631 | 0.9 | 0.36812 | 0.46 | 1.28 | -1.6268 | 0.6371 | 0 | None | None | ne | odbaceno |
| crypto:BRK20:4w:long | 80 | 1.0375 | 2.5224 | 0.6442 | 0.84 | 0.40091 | -0.06 | 1.78 | -0.8837 | 0.7675 | 67 | -0.1696 | -0.12 | ne | odbaceno |
| stocks:HIGH_BRK:5d:short | 135 | 0.6963 | 0.1443 | 0.2155 | 0.83 | 0.40654 | 0.97 | -0.06 | 0.1117 | 0.4263 | - | - | - | ne | odbaceno |
| stocks:SPIKE_UP:20d:long | 49 | 2.3308 | 0.5623 | 0.7907 | 0.82 | 0.41222 | 1.23 | -0.23 | -9.9245 | 2.0608 | - | - | - | ne | odbaceno |
| alts:ATTN:4w:short | 79 | 0.7118 | 0.8724 | 0.2684 | 0.76 | 0.44725 | 0.51 | 0.84 | 2.1076 | 0.4418 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_UP:5d:long | 203 | 0.5254 | 0.2968 | 0.2432 | 0.75 | 0.45325 | 0.46 | 0.6 | -0.398 | 0.2554 | - | - | - | ne | odbaceno |
| commodities:HIGH_BRK:10d:long | 20 | 0.8672 | 0.7545 | 0.1775 | 0.74 | None | 0.73 | 0.23 | -0.2803 | 0.5972 | 0 | None | None | ne | premalo |
| stocks:VOLUP:4w:long | 76 | 0.5628 | -0.5339 | 0.146 | 0.73 | 0.46539 | 0.8 | 0.31 | -1.6525 | 0.2928 | - | - | - | ne | odbaceno |
| crypto:REV5:4w:short | 80 | 1.1214 | 1.6261 | 0.6891 | 0.73 | 0.46539 | 1.12 | -0.48 | 5.9862 | 0.8514 | 67 | -1.6434 | -0.87 | ne | odbaceno |
| stocks:SPIKE_DN:20d:short | 44 | 1.4257 | 3.0246 | 0.9162 | 0.71 | 0.4777 | 0.94 | 0.05 | 2.6942 | 1.1557 | - | - | - | ne | odbaceno |
| crypto:HIGH_BRK:14d:short | 58 | 2.4401 | 2.9246 | 1.1264 | 0.68 | 0.4965 | 0.56 | 0.39 | 8.687 | 2.1701 | 31 | -4.0969 | -1.24 | ne | odbaceno |
| commodities:ATTN:4w:short | 74 | 0.316 | -0.4926 | 0.0543 | 0.61 | 0.54186 | -0.15 | 0.9 | 4.1016 | 0.046 | 0 | None | None | ne | odbaceno |
| alts:SPIKE_DN:14d:short | 135 | 1.696 | 6.7814 | 1.3844 | 0.59 | 0.55519 | 1.81 | -0.16 | 7.7331 | 1.426 | 0 | None | None | ne | odbaceno |
| crypto:ATTN:1w:short | 319 | 0.1667 | 0.2422 | 0.1063 | 0.58 | 0.56191 | -0.48 | 2.12 | 0.1539 | -0.1033 | 270 | 0.1579 | 0.57 | ne | odbaceno |
| stocks:VOLUP:2w:long | 153 | 0.1848 | -0.0945 | 0.074 | 0.53 | 0.59611 | 0.45 | 0.3 | 0.4231 | -0.0852 | - | - | - | ne | odbaceno |
| crypto:MOM12_1:1w:short | 291 | 0.1412 | 0.2527 | 0.0919 | 0.53 | 0.59611 | 0.08 | 0.73 | -0.3542 | -0.1288 | 220 | 0.1065 | 0.34 | ne | odbaceno |
| stocks:MOM12_1:4w:short | 64 | 0.3934 | 0.4788 | 0.1963 | 0.52 | 0.60306 | -0.25 | 1.24 | 2.4159 | 0.1234 | - | - | - | ne | odbaceno |
| crypto:SPIKE_UP:28d:short | 53 | 2.0128 | 5.9057 | 0.2381 | 0.52 | 0.60306 | -1.3 | 2.44 | 11.2471 | 1.7428 | 17 | -29.5347 | -1.24 | ne | odbaceno |
| commodities:HIGH_BRK:20d:long | 9 | 0.6528 | 1.3042 | -0.1052 | 0.52 | None | 0.16 | 0.55 | None | 0.3828 | 0 | None | None | ne | premalo |
| commodities:BRK20:4w:short | 76 | 0.2673 | -0.0493 | 0.0145 | 0.45 | 0.65271 | 0.8 | -0.1 | -1.619 | -0.0027 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:20d:short | 33 | 0.919 | -0.3988 | -0.289 | 0.43 | 0.6672 | 0.48 | 0.0 | -5.4108 | 0.649 | - | - | - | ne | odbaceno |
| alts:VOLUP:4w:short | 80 | 0.2921 | 0.3645 | 0.0682 | 0.41 | 0.68181 | -0.26 | 1.18 | 2.3373 | 0.0221 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_UP:10d:short | 35 | 0.4868 | 1.4683 | 0.1467 | 0.41 | 0.68181 | 0.83 | -0.0 | 2.0307 | 0.2168 | 0 | None | None | ne | odbaceno |
| alts:BRK20:4w:long | 80 | 0.4372 | -0.2257 | -0.2511 | 0.4 | 0.68916 | 0.86 | -0.79 | 0.2774 | 0.1672 | 0 | None | None | ne | odbaceno |
| crypto:HIGH52:4w:long | 72 | 0.4821 | 0.4927 | -0.1205 | 0.36 | 0.71885 | 0.38 | 0.08 | -1.8036 | 0.2121 | 51 | -0.5868 | -0.31 | ne | odbaceno |
| stocks:BRK20:4w:long | 76 | 0.2106 | 0.2716 | 0.0627 | 0.35 | 0.72634 | 0.29 | 0.21 | -0.022 | -0.0594 | - | - | - | ne | odbaceno |
| alts:ATTN:2w:short | 159 | 0.1449 | -0.025 | -0.0728 | 0.34 | 0.73386 | 0.26 | 0.23 | -0.8774 | -0.1251 | 0 | None | None | ne | odbaceno |
| alts:SPIKE_DN:3d:short | 276 | 0.4578 | 3.7059 | 0.2684 | 0.32 | 0.74897 | 0.15 | 0.39 | 1.6471 | 0.1878 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:28d:short | 26 | 1.9913 | 9.6693 | -0.3887 | 0.24 | None | 0.22 | 0.1 | 13.6033 | 1.7213 | 14 | -4.7473 | -0.58 | ne | premalo |
| stocks:MOM12_1:1w:long | 259 | 0.0476 | 0.2169 | -0.0059 | 0.2 | 0.84148 | -0.03 | 0.26 | -0.0707 | -0.2224 | - | - | - | ne | odbaceno |
| alts:REV5:1w:short | 323 | 0.0336 | 0.1465 | -0.0278 | 0.13 | 0.89657 | -0.3 | 0.66 | 1.8435 | -0.2364 | 0 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:5d:short | 42 | 0.0742 | -0.2933 | -0.342 | 0.12 | 0.90448 | -0.93 | 0.68 | 0.9308 | -0.1958 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:10d:short | 85 | 0.1534 | 0.9011 | -0.3217 | 0.09 | 0.92829 | -0.7 | 1.41 | 5.0767 | -0.1166 | - | - | - | ne | odbaceno |
| crypto:ATTN:4w:short | 79 | 0.089 | 0.8914 | -0.1878 | 0.09 | 0.92829 | -0.71 | 1.78 | 0.6402 | -0.181 | 66 | -0.3125 | -0.18 | ne | odbaceno |
| commodities:SPIKE_DN:5d:long | 61 | 0.0507 | 0.2401 | -0.1737 | 0.09 | 0.92829 | -0.67 | 0.6 | -0.2672 | -0.2193 | 0 | None | None | ne | odbaceno |
| crypto:HIGH52:1w:short | 291 | 0.0163 | 0.5848 | -0.0358 | 0.06 | 0.95216 | 0.19 | -0.12 | -0.8065 | -0.2537 | 220 | 0.0546 | 0.16 | ne | odbaceno |
| alts:BRK20:1w:short | 323 | 0.0049 | -0.0776 | -0.055 | 0.02 | 0.98404 | -0.67 | 1.0 | 0.5585 | -0.2651 | 0 | None | None | ne | odbaceno |
| alts:HIGH_BRK:7d:long | 158 | 0.0243 | -3.0217 | -0.8979 | 0.01 | 0.99202 | 0.45 | -0.38 | 0.2342 | -0.2457 | 0 | None | None | ne | odbaceno |
| alts:LOWVOL:1w:long | 318 | -0.0144 | 0.119 | -0.0812 | -0.07 | 0.94419 | -1.51 | 2.37 | 0.3613 | -0.2844 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:10d:long | 68 | -0.1443 | -0.1878 | -0.7411 | -0.09 | 0.92829 | 0.33 | -0.38 | 1.7732 | -0.4143 | - | - | - | ne | odbaceno |
| commodities:SPIKE_UP:20d:short | 21 | -0.2368 | 1.5731 | -0.7775 | -0.1 | None | 3.22 | -1.17 | -2.2635 | -0.5068 | 0 | None | None | ne | premalo |
| stocks:MOM12_1:2w:short | 129 | -0.0454 | -0.1843 | -0.1225 | -0.11 | 0.91241 | -0.76 | 0.78 | 1.214 | -0.3154 | - | - | - | ne | odbaceno |
| crypto:MOM12_1:4w:long | 72 | -0.1769 | -1.5434 | -0.6226 | -0.14 | 0.88866 | 0.14 | -0.51 | -2.28 | -0.4469 | 51 | 1.5427 | 0.92 | ne | odbaceno |
| alts:HIGH_BRK:3d:short | 158 | -0.1843 | 0.5323 | -0.4635 | -0.14 | 0.88866 | -0.65 | 0.45 | 6.2517 | -0.4543 | 0 | None | None | ne | odbaceno |
| crypto:REV5:1w:short | 323 | -0.0552 | 0.4366 | -0.1201 | -0.15 | 0.88076 | -0.71 | 1.28 | 1.364 | -0.3252 | 275 | -0.5723 | -1.55 | ne | odbaceno |
| stocks:HIGH_BRK:10d:short | 68 | -0.3157 | -0.2722 | -1.129 | -0.2 | 0.84148 | -0.6 | 0.23 | -2.2332 | -0.5857 | - | - | - | ne | odbaceno |
| alts:REV5:2w:short | 161 | -0.1129 | 0.7363 | -0.2333 | -0.21 | 0.83367 | -0.62 | 0.59 | 2.0512 | -0.3829 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_UP:20d:long | 21 | -0.5232 | -2.3331 | -2.6576 | -0.22 | None | -3.84 | 1.02 | 1.5035 | -0.7932 | 0 | None | None | ne | premalo |
| alts:VOLUP:4w:long | 80 | -0.2437 | -0.07 | -0.891 | -0.23 | 0.81809 | 0.05 | -0.7 | 0.4249 | -0.5137 | 0 | None | None | ne | odbaceno |
| crypto:VOLUP:1w:short | 323 | -0.0712 | 0.4935 | -0.1219 | -0.25 | 0.80259 | -0.03 | -0.36 | 0.6004 | -0.3412 | 275 | -0.4536 | -1.26 | ne | odbaceno |
| commodities:SPIKE_DN:10d:short | 36 | -0.193 | 0.8118 | -0.5102 | -0.26 | 0.79486 | -0.66 | 0.63 | 1.3328 | -0.463 | 0 | None | None | ne | odbaceno |
| commodities:REV5:2w:long | 154 | -0.086 | -0.0196 | -0.1881 | -0.29 | 0.77182 | -0.68 | 0.28 | -0.4292 | -0.356 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:28d:long | 26 | -2.6513 | -10.3293 | -8.3531 | -0.32 | None | -0.28 | -0.15 | -14.2633 | -2.9213 | 14 | 4.0873 | 0.5 | ne | premalo |
| stocks:REV5:4w:short | 76 | -0.2546 | -0.0767 | -0.4604 | -0.34 | 0.73386 | 0.09 | -0.49 | 4.7542 | -0.5246 | - | - | - | ne | odbaceno |
| stocks:VOLUP:4w:short | 76 | -0.2257 | 0.4066 | -0.4216 | -0.35 | 0.72634 | 0.5 | -0.87 | -1.4742 | -0.4957 | - | - | - | ne | odbaceno |
| stocks:SPIKE_DN:10d:long | 85 | -0.6134 | -1.3611 | -1.639 | -0.35 | 0.72634 | 0.52 | -1.62 | -5.5367 | -0.8834 | - | - | - | ne | odbaceno |
| crypto:REV5:2w:short | 161 | -0.2148 | 0.2227 | -0.3875 | -0.35 | 0.72634 | -0.63 | 0.37 | 3.0607 | -0.4848 | 137 | -1.0094 | -1.47 | ne | odbaceno |
| commodities:LOWVOL:4w:short | 74 | -0.2647 | -0.026 | -0.5131 | -0.39 | 0.69654 | 0.26 | -0.76 | -1.7954 | -0.5347 | 0 | None | None | ne | odbaceno |
| stocks:HIGH52:4w:long | 64 | -0.2453 | 0.1349 | -0.4086 | -0.4 | 0.68916 | -1.53 | 0.85 | 2.5944 | -0.5153 | - | - | - | ne | odbaceno |
| alts:VOLUP:2w:short | 161 | -0.1609 | 0.0128 | -0.2661 | -0.41 | 0.68181 | 0.04 | -0.75 | 0.6376 | -0.4309 | 0 | None | None | ne | odbaceno |
| stocks:REV5:1w:long | 310 | -0.0743 | -0.3701 | -0.1151 | -0.42 | 0.67449 | -0.07 | -0.51 | -0.0575 | -0.3443 | - | - | - | ne | odbaceno |
| alts:HIGH_BRK:7d:short | 158 | -0.8843 | 2.1617 | -1.2045 | -0.43 | 0.6672 | -0.82 | 0.15 | -1.0942 | -1.1543 | 0 | None | None | ne | odbaceno |
| commodities:MOM12_1:4w:long | 64 | -0.3282 | -0.1827 | -0.5077 | -0.46 | 0.64552 | -0.29 | -0.35 | -2.0188 | -0.5982 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:2w:long | 153 | -0.1232 | -0.0155 | -0.1734 | -0.48 | 0.63123 | -1.11 | 0.26 | -0.1332 | -0.3932 | - | - | - | ne | odbaceno |
| stocks:BRK20:1w:long | 307 | -0.0762 | 0.0778 | -0.1141 | -0.5 | 0.61708 | -0.69 | -0.08 | -0.0587 | -0.3462 | - | - | - | ne | odbaceno |
| alts:HIGH_BRK:3d:long | 158 | -0.6757 | -1.3923 | -1.0409 | -0.5 | 0.61708 | 0.11 | -0.81 | -7.1117 | -0.9457 | 0 | None | None | ne | odbaceno |
| stocks:REV5:2w:long | 154 | -0.2082 | -0.2684 | -0.2949 | -0.58 | 0.56191 | 0.83 | -1.75 | -1.5333 | -0.4782 | - | - | - | ne | odbaceno |
| alts:REV5:2w:long | 161 | -0.234 | -0.7683 | -0.3975 | -0.6 | 0.54851 | 0.54 | -2.85 | -0.6424 | -0.504 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:20d:long | 33 | -1.379 | -0.0612 | -2.0503 | -0.64 | 0.52217 | -0.62 | -0.19 | 4.9508 | -1.649 | - | - | - | ne | odbaceno |
| commodities:ATTN:4w:long | 74 | -0.3322 | -0.4985 | -0.4546 | -0.67 | 0.50286 | -0.7 | -0.26 | 1.7643 | -0.6022 | 0 | None | None | ne | odbaceno |
| commodities:REV5:4w:short | 76 | -0.3898 | 0.2503 | -0.5881 | -0.68 | 0.4965 | -0.28 | -0.63 | -0.4083 | -0.6598 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:28d:long | 53 | -2.6728 | -6.5657 | -4.0773 | -0.69 | 0.49019 | 1.16 | -2.56 | -11.9071 | -2.9428 | 17 | 28.8747 | 1.22 | ne | odbaceno |
| alts:MOM12_1:4w:long | 72 | -0.6433 | -0.2585 | -0.9755 | -0.71 | 0.4777 | -0.46 | -0.55 | -2.495 | -0.9133 | 0 | None | None | ne | odbaceno |
| alts:BRK20:2w:short | 161 | -0.2984 | -0.2213 | -0.4724 | -0.73 | 0.46539 | -1.12 | 0.6 | -0.3034 | -0.5684 | 0 | None | None | ne | odbaceno |
| stocks:MOM12_1:1w:short | 259 | -0.1488 | -0.0395 | -0.1841 | -0.77 | 0.4413 | -1.24 | 0.34 | 0.4919 | -0.4188 | - | - | - | ne | odbaceno |
| stocks:ATTN:2w:long | 149 | -0.1866 | -0.1837 | -0.2571 | -0.77 | 0.4413 | -0.29 | -0.84 | -0.5451 | -0.4566 | - | - | - | ne | odbaceno |
| commodities:SPIKE_DN:10d:long | 36 | -0.567 | -1.5718 | -0.9518 | -0.77 | 0.4413 | -0.03 | -1.49 | -2.0928 | -0.837 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:2w:short | 153 | -0.2982 | -0.1719 | -0.3673 | -0.78 | 0.43539 | -0.88 | -0.21 | 0.4482 | -0.5682 | - | - | - | ne | odbaceno |
| stocks:VOLUP:1w:long | 307 | -0.1424 | -0.2548 | -0.1835 | -0.8 | 0.42371 | -0.88 | -0.29 | 0.1669 | -0.4124 | - | - | - | ne | odbaceno |
| crypto:HIGH52:1w:long | 291 | -0.2581 | -0.2185 | -0.3457 | -0.8 | 0.42371 | -0.56 | -0.6 | -1.3786 | -0.5281 | 220 | -0.2156 | -0.56 | ne | odbaceno |
| stocks:HIGH52:4w:short | 64 | -0.8569 | -0.361 | -1.185 | -0.82 | 0.41222 | -1.27 | 0.14 | 4.2804 | -1.1269 | - | - | - | ne | odbaceno |
| commodities:ATTN:2w:long | 149 | -0.1939 | -0.2349 | -0.2381 | -0.82 | 0.41222 | -1.13 | -0.01 | 0.7667 | -0.4639 | 0 | None | None | ne | odbaceno |
| commodities:LOWVOL:4w:long | 74 | -0.3732 | -0.0905 | -0.5106 | -0.84 | 0.40091 | -0.51 | -0.66 | -0.6227 | -0.6432 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:2w:long | 145 | -0.5111 | -0.4918 | -0.7438 | -0.86 | 0.38979 | -1.0 | -0.23 | -1.9769 | -0.7811 | 107 | 0.3697 | 0.53 | ne | odbaceno |
| crypto:HIGH_BRK:14d:long | 58 | -3.1001 | -3.5846 | -4.6489 | -0.87 | 0.3843 | -0.7 | -0.51 | -9.347 | -3.3701 | 31 | 3.4369 | 1.04 | ne | odbaceno |
| alts:SPIKE_DN:14d:long | 135 | -2.556 | -7.6414 | -5.0781 | -0.88 | 0.37886 | -2.25 | 0.03 | -8.5931 | -2.826 | 0 | None | None | ne | odbaceno |
| commodities:MOM12_1:2w:long | 129 | -0.3021 | -0.1772 | -0.3741 | -0.88 | 0.37886 | -0.55 | -0.69 | -1.0189 | -0.5721 | 0 | None | None | ne | odbaceno |
| stocks:REV5:4w:long | 76 | -0.6689 | -0.8437 | -1.0135 | -0.9 | 0.36812 | -0.81 | -0.49 | 0.1495 | -0.9389 | - | - | - | ne | odbaceno |
| alts:SPIKE_DN:3d:long | 276 | -1.3178 | -4.5659 | -2.3804 | -0.91 | 0.36282 | -0.56 | -0.89 | -2.5071 | -1.5878 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:20d:long | 44 | -1.8857 | -3.4846 | -2.8616 | -0.94 | 0.34722 | -1.13 | -0.18 | -3.1542 | -2.1557 | - | - | - | ne | odbaceno |
| stocks:HIGH52:2w:long | 129 | -0.2798 | -0.1786 | -0.3401 | -0.96 | 0.33706 | -2.08 | 0.63 | 0.282 | -0.5498 | - | - | - | ne | odbaceno |
| stocks:SPIKE_UP:20d:short | 49 | -2.7908 | -1.0223 | -3.4581 | -0.98 | 0.32709 | -1.35 | 0.13 | 9.4645 | -3.0608 | - | - | - | ne | odbaceno |
| alts:MOM12_1:2w:long | 145 | -0.4348 | -0.2939 | -0.5981 | -1.0 | 0.31731 | -0.23 | -1.43 | -2.2796 | -0.7048 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:1w:short | 307 | -0.1854 | 0.3475 | -0.2271 | -1.02 | 0.30773 | -0.35 | -1.09 | -0.352 | -0.4554 | - | - | - | ne | odbaceno |
| stocks:ATTN:1w:short | 299 | -0.1165 | 0.0468 | -0.142 | -1.02 | 0.30773 | -0.71 | -0.73 | 0.1209 | -0.3865 | - | - | - | ne | odbaceno |
| alts:REV5:4w:long | 80 | -0.738 | -1.1187 | -1.0464 | -1.04 | 0.29834 | 0.07 | -1.95 | -0.5503 | -1.008 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_UP:10d:long | 35 | -1.2468 | -2.2283 | -1.8507 | -1.06 | 0.28914 | -1.59 | -0.29 | -2.7907 | -1.5168 | 0 | None | None | ne | odbaceno |
| alts:MOM12_1:2w:short | 145 | -0.4683 | 0.2394 | -0.5493 | -1.07 | 0.28462 | -1.13 | -0.19 | -0.7268 | -0.7383 | 0 | None | None | ne | odbaceno |
| commodities:LOWVOL:2w:short | 149 | -0.4104 | -0.1498 | -0.5275 | -1.09 | 0.27571 | -0.14 | -1.3 | -0.9015 | -0.6804 | 0 | None | None | ne | odbaceno |
| commodities:ATTN:2w:short | 149 | -0.2844 | -0.3355 | -0.3534 | -1.12 | 0.26271 | -1.81 | 0.17 | 0.7369 | -0.5544 | 0 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:20d:short | 9 | -1.4128 | -2.0642 | -2.2976 | -1.12 | None | -0.59 | -0.92 | None | -1.6828 | 0 | None | None | ne | premalo |
| stocks:HIGH52:2w:short | 129 | -0.4816 | -0.1859 | -0.5588 | -1.13 | 0.25848 | -1.6 | 0.15 | 1.7434 | -0.7516 | - | - | - | ne | odbaceno |
| stocks:ATTN:4w:short | 74 | -0.61 | 0.1523 | -0.733 | -1.15 | 0.25014 | -0.14 | -1.43 | 0.1906 | -0.88 | - | - | - | ne | odbaceno |
| stocks:ATTN:1w:long | 299 | -0.1425 | -0.1817 | -0.1752 | -1.16 | 0.24605 | -1.08 | -0.55 | 0.2382 | -0.4125 | - | - | - | ne | odbaceno |
| stocks:REV5:2w:short | 154 | -0.4965 | -0.246 | -0.5747 | -1.18 | 0.238 | -0.7 | -0.99 | 0.6542 | -0.7665 | - | - | - | ne | odbaceno |
| stocks:VOLUP:2w:short | 153 | -0.4432 | -0.0951 | -0.5302 | -1.23 | 0.2187 | -1.18 | -0.55 | 0.2037 | -0.7132 | - | - | - | ne | odbaceno |
| commodities:LOWVOL:2w:long | 149 | -0.2701 | -0.1872 | -0.3192 | -1.23 | 0.2187 | -0.76 | -0.97 | -0.1434 | -0.5401 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:2w:short | 149 | -0.3214 | -0.5746 | -0.3743 | -1.26 | 0.20767 | 0.02 | -2.17 | -0.2127 | -0.5914 | - | - | - | ne | odbaceno |
| alts:MOM12_1:4w:short | 72 | -1.2398 | 0.4981 | -1.4579 | -1.28 | 0.20055 | -0.89 | -0.92 | -0.829 | -1.5098 | 0 | None | None | ne | odbaceno |
| crypto:ATTN:2w:long | 159 | -0.8905 | -0.8493 | -1.1251 | -1.31 | 0.1902 | -0.73 | -1.33 | -4.4112 | -1.1605 | 134 | 1.6069 | 1.92 | ne | odbaceno |
| commodities:HIGH_BRK:5d:long | 42 | -0.8342 | -0.4667 | -1.0498 | -1.32 | 0.18684 | -0.48 | -1.24 | -1.6908 | -1.1042 | 0 | None | None | ne | odbaceno |
| crypto:VOLUP:2w:long | 161 | -0.8007 | -1.3898 | -0.9973 | -1.33 | 0.18352 | -0.75 | -1.21 | 0.1838 | -1.0707 | 137 | -0.0633 | -0.09 | ne | odbaceno |
| alts:REV5:4w:short | 80 | -1.716 | -1.3164 | -2.0655 | -1.33 | 0.18352 | -1.22 | -0.54 | 1.0124 | -1.986 | 0 | None | None | ne | odbaceno |
| commodities:HIGH52:4w:long | 64 | -0.716 | -0.2875 | -0.8547 | -1.35 | 0.17702 | -0.16 | -1.56 | -2.6964 | -0.986 | 0 | None | None | ne | odbaceno |
| commodities:HIGH52:4w:short | 64 | -0.7908 | -0.8613 | -1.0341 | -1.35 | 0.17702 | -1.77 | 0.06 | -0.4073 | -1.0608 | 0 | None | None | ne | odbaceno |
| alts:HIGH_BRK:14d:long | 79 | -3.7013 | -3.1998 | -4.5538 | -1.36 | 0.17383 | -0.45 | -1.43 | -8.6321 | -3.9713 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:5d:long | 135 | -1.1563 | -0.6043 | -1.4001 | -1.37 | 0.17069 | -1.35 | -0.39 | -0.5717 | -1.4263 | - | - | - | ne | odbaceno |
| commodities:HIGH_BRK:10d:short | 20 | -1.6272 | -1.5145 | -2.2475 | -1.39 | None | -1.2 | -0.65 | -0.4797 | -1.8972 | 0 | None | None | ne | premalo |
| stocks:HIGH52:1w:short | 259 | -0.2828 | -0.0005 | -0.3123 | -1.4 | 0.16151 | -1.74 | -0.0 | 0.4105 | -0.5528 | - | - | - | ne | odbaceno |
| alts:MOM12_1:1w:long | 291 | -0.283 | -0.3728 | -0.3229 | -1.4 | 0.16151 | -0.9 | -1.11 | -1.2063 | -0.553 | 0 | None | None | ne | odbaceno |
| alts:MOM12_1:1w:short | 291 | -0.2785 | 0.015 | -0.3119 | -1.4 | 0.16151 | -1.99 | 0.23 | -0.1921 | -0.5485 | 0 | None | None | ne | odbaceno |
| commodities:REV5:2w:short | 154 | -0.4064 | -0.1198 | -0.4952 | -1.4 | 0.16151 | -1.6 | -0.38 | -0.9351 | -0.6764 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_UP:5d:short | 203 | -0.9854 | -0.7568 | -1.1189 | -1.41 | 0.15854 | -1.04 | -0.95 | -0.062 | -1.2554 | - | - | - | ne | odbaceno |
| alts:HIGH52:4w:long | 72 | -1.3664 | -0.2601 | -1.6303 | -1.42 | 0.15561 | -1.03 | -0.96 | -3.4407 | -1.6364 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:20d:long | 16 | -2.3455 | -2.9569 | -3.5223 | -1.42 | None | -0.57 | -2.2 | -5.6655 | -2.6155 | 0 | None | None | ne | premalo |
| stocks:REV5:1w:short | 310 | -0.2657 | -0.2516 | -0.2962 | -1.44 | 0.14987 | -1.76 | -0.34 | 0.5557 | -0.5357 | - | - | - | ne | odbaceno |
| commodities:REV5:4w:long | 76 | -0.7981 | -1.2178 | -0.962 | -1.45 | 0.14706 | -1.12 | -0.91 | 0.3453 | -1.0681 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:4w:short | 74 | -1.7605 | 0.6483 | -2.0301 | -1.46 | 0.14429 | -0.04 | -1.77 | 3.2493 | -2.0305 | - | - | - | ne | odbaceno |
| commodities:BRK20:2w:short | 153 | -0.4574 | -0.2527 | -0.5202 | -1.46 | 0.14429 | -0.51 | -1.49 | -1.2189 | -0.7274 | 0 | None | None | ne | odbaceno |
| commodities:VOLUP:2w:short | 153 | -0.4454 | -0.4149 | -0.511 | -1.48 | 0.13887 | 0.62 | -2.46 | -0.6515 | -0.7154 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:5d:short | 61 | -0.8107 | -1.0001 | -1.0315 | -1.48 | 0.13887 | -0.72 | -1.3 | -0.4928 | -1.0807 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:2w:short | 149 | -0.7367 | 0.0839 | -0.8424 | -1.51 | 0.13104 | -0.4 | -1.66 | 1.1058 | -1.0067 | - | - | - | ne | odbaceno |
| crypto:SPIKE_UP:14d:long | 110 | -2.638 | -2.8595 | -3.1118 | -1.57 | 0.11642 | -0.21 | -2.28 | -3.7338 | -2.908 | 48 | 2.0714 | 0.75 | ne | odbaceno |
| stocks:LOWVOL:1w:short | 299 | -0.3558 | 0.176 | -0.3901 | -1.6 | 0.1096 | -0.71 | -1.52 | 0.313 | -0.6258 | - | - | - | ne | odbaceno |
| alts:HIGH52:4w:short | 72 | -1.7518 | 0.1091 | -1.9997 | -1.65 | 0.09894 | -0.72 | -1.75 | -4.2715 | -2.0218 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:4w:short | 76 | -1.3662 | -0.4751 | -1.5963 | -1.67 | 0.09492 | -1.17 | -1.18 | -1.0491 | -1.6362 | - | - | - | ne | odbaceno |
| alts:BRK20:2w:long | 161 | -0.8614 | -1.3443 | -1.1285 | -1.7 | 0.08913 | -0.57 | -2.52 | -0.2411 | -1.1314 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:4w:long | 74 | -0.7948 | -0.7581 | -0.9295 | -1.73 | 0.08363 | -2.31 | -0.15 | -1.1169 | -1.0648 | - | - | - | ne | odbaceno |
| stocks:HIGH52:1w:long | 259 | -0.2855 | -0.2317 | -0.312 | -1.76 | 0.07841 | -2.8 | 0.2 | -0.2406 | -0.5555 | - | - | - | ne | odbaceno |
| alts:ATTN:1w:short | 319 | -0.3664 | -0.1482 | -0.4534 | -1.76 | 0.07841 | -1.38 | -1.14 | -0.6207 | -0.6364 | 0 | None | None | ne | odbaceno |
| commodities:VOLUP:4w:long | 76 | -0.947 | -0.1131 | -1.095 | -1.77 | 0.07673 | -0.97 | -1.51 | -2.7653 | -1.217 | 0 | None | None | ne | odbaceno |
| commodities:HIGH52:2w:long | 129 | -0.4933 | -0.7346 | -0.5844 | -1.84 | 0.06577 | -1.17 | -1.42 | -1.5756 | -0.7633 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:4w:long | 74 | -1.3574 | -1.5247 | -1.5572 | -1.88 | 0.06011 | -0.72 | -1.9 | 0.7571 | -1.6274 | - | - | - | ne | odbaceno |
| commodities:ATTN:1w:short | 298 | -0.233 | -0.2279 | -0.254 | -1.88 | 0.06011 | -1.34 | -1.33 | -0.1294 | -0.503 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:5d:long | 178 | -1.0643 | -1.8061 | -1.2478 | -1.89 | 0.05876 | -1.04 | -1.84 | -0.0747 | -1.3343 | - | - | - | ne | odbaceno |
| commodities:MOM12_1:4w:short | 64 | -1.1683 | -0.5946 | -1.3258 | -1.89 | 0.05876 | -2.17 | -0.4 | -0.999 | -1.4383 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:1w:long | 291 | -0.5418 | -0.937 | -0.5941 | -1.95 | 0.05118 | -0.92 | -2.0 | -1.735 | -0.8118 | 220 | -0.0906 | -0.26 | ne | odbaceno |
| crypto:HIGH_BRK:7d:long | 110 | -3.9469 | -3.975 | -4.5646 | -1.97 | 0.04884 | -2.23 | -0.55 | -15.6175 | -4.2169 | 56 | 2.6915 | 1.27 | ne | odbaceno |
| commodities:LOWVOL:1w:short | 298 | -0.3685 | -0.054 | -0.3982 | -1.98 | 0.0477 | -1.43 | -1.37 | -0.2354 | -0.6385 | 0 | None | None | ne | odbaceno |
| commodities:BRK20:4w:long | 76 | -0.9637 | -0.3047 | -1.0667 | -1.99 | 0.04659 | -1.35 | -1.45 | -2.3892 | -1.2337 | 0 | None | None | ne | odbaceno |
| crypto:ATTN:1w:long | 319 | -0.8308 | -1.1744 | -0.954 | -2.06 | 0.0394 | -1.45 | -1.66 | -1.5322 | -1.1008 | 270 | 0.6546 | 1.56 | ne | odbaceno |
| alts:HIGH52:2w:short | 145 | -0.9751 | -0.5225 | -1.0995 | -2.06 | 0.0394 | -1.3 | -1.63 | -3.0975 | -1.2451 | 0 | None | None | ne | odbaceno |
| crypto:VOLUP:4w:long | 80 | -2.5256 | -1.4585 | -3.089 | -2.11 | 0.03486 | -1.95 | -0.84 | -3.4618 | -2.7956 | 67 | -0.5917 | -0.34 | ne | odbaceno |
| commodities:VOLUP:4w:short | 76 | -1.2752 | -1.3258 | -1.431 | -2.11 | 0.03486 | -1.55 | -1.41 | -2.9109 | -1.5452 | 0 | None | None | ne | odbaceno |
| commodities:REV5:1w:short | 309 | -0.3171 | -0.1146 | -0.3457 | -2.12 | 0.03401 | -1.63 | -1.35 | -0.426 | -0.5871 | 0 | None | None | ne | odbaceno |
| alts:ATTN:4w:long | 79 | -2.2647 | -3.2589 | -2.7588 | -2.17 | 0.03001 | -0.51 | -3.14 | -4.3982 | -2.5347 | 0 | None | None | ne | odbaceno |
| commodities:MOM12_1:1w:long | 258 | -0.3574 | -0.3837 | -0.3878 | -2.21 | 0.02711 | -1.29 | -1.92 | -0.7992 | -0.6274 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:2w:long | 149 | -0.6798 | -0.8814 | -0.7549 | -2.22 | 0.02642 | -1.21 | -1.91 | -0.1813 | -0.9498 | - | - | - | ne | odbaceno |
| commodities:REV5:1w:long | 309 | -0.3418 | -0.4593 | -0.3947 | -2.3 | 0.02145 | -1.57 | -1.67 | -1.0807 | -0.6118 | 0 | None | None | da | odbaceno |
| alts:SPIKE_UP:14d:long | 160 | -3.0889 | -7.0736 | -3.6199 | -2.31 | 0.02089 | -2.55 | -0.61 | -6.9778 | -3.3589 | 0 | None | None | da | odbaceno |
| stocks:VOLUP:1w:short | 307 | -0.3841 | -0.3715 | -0.4158 | -2.37 | 0.01779 | -2.44 | -0.85 | -0.0118 | -0.6541 | - | - | - | da | odbaceno |
| crypto:REV5:4w:long | 80 | -2.8881 | -2.2545 | -3.2871 | -2.39 | 0.01685 | -0.85 | -3.17 | -3.8593 | -3.1581 | 67 | -0.0801 | -0.06 | da | odbaceno |
| crypto:VOLUP:1w:long | 323 | -0.8544 | -1.0497 | -1.0039 | -2.39 | 0.01685 | -1.27 | -2.55 | -1.1892 | -1.1244 | 275 | -0.123 | -0.28 | da | odbaceno |
| alts:HIGH52:2w:long | 145 | -1.1729 | -0.7907 | -1.2828 | -2.45 | 0.01429 | -2.0 | -1.42 | -1.9942 | -1.4429 | 0 | None | None | da | odbaceno |
| alts:HIGH52:1w:short | 291 | -0.5069 | -0.2589 | -0.5416 | -2.46 | 0.01389 | -2.69 | -0.83 | -0.5747 | -0.7769 | 0 | None | None | da | odbaceno |
| alts:VOLUP:1w:short | 323 | -0.5024 | -0.2067 | -0.5535 | -2.46 | 0.01389 | -2.4 | -0.89 | 0.2602 | -0.7724 | 0 | None | None | da | odbaceno |
| commodities:VOLUP:2w:long | 153 | -0.6594 | -0.8734 | -0.7328 | -2.47 | 0.01351 | -1.51 | -2.01 | -0.5267 | -0.9294 | 0 | None | None | da | odbaceno |
| commodities:ATTN:1w:long | 298 | -0.2732 | -0.1896 | -0.2887 | -2.47 | 0.01351 | -1.98 | -1.48 | 0.0614 | -0.5432 | 0 | None | None | da | odbaceno |
| commodities:BRK20:2w:long | 153 | -0.6325 | -0.6863 | -0.6921 | -2.54 | 0.01109 | -1.02 | -2.64 | -0.5972 | -0.9025 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_UP:7d:long | 221 | -2.5314 | -3.6981 | -2.9117 | -2.55 | 0.01077 | -0.43 | -4.37 | -5.3508 | -2.8014 | 106 | -0.568 | -0.38 | da | odbaceno |
| alts:REV5:1w:long | 323 | -0.5685 | -1.0596 | -0.6758 | -2.65 | 0.00805 | -0.94 | -3.5 | -0.7017 | -0.8385 | 0 | None | None | da | odbaceno |
| alts:BRK20:1w:long | 323 | -0.5933 | -0.8342 | -0.6619 | -2.67 | 0.00759 | -1.62 | -2.4 | -0.7099 | -0.8633 | 0 | None | None | da | odbaceno |
| stocks:LOWVOL:1w:long | 299 | -0.4158 | -0.3038 | -0.4451 | -2.69 | 0.00715 | -1.92 | -1.89 | -0.2541 | -0.6858 | - | - | - | da | odbaceno |
| commodities:MOM12_1:2w:short | 129 | -0.7492 | -0.6331 | -0.8172 | -2.69 | 0.00715 | -2.92 | -0.84 | -0.6661 | -1.0192 | 0 | None | None | da | odbaceno |
| crypto:ATTN:4w:long | 79 | -3.1751 | -3.01 | -3.5353 | -2.71 | 0.00673 | -2.42 | -1.3 | -9.4896 | -3.4451 | 66 | 1.5673 | 1.06 | da | odbaceno |
| commodities:LOWVOL:1w:long | 298 | -0.2805 | -0.2835 | -0.2996 | -2.71 | 0.00673 | -2.19 | -1.6 | -0.1869 | -0.5505 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_DN:7d:long | 130 | -5.6549 | -7.0293 | -6.6517 | -2.82 | 0.0048 | -1.1 | -2.88 | -10.7089 | -5.9249 | 35 | -0.9329 | -0.24 | da | odbaceno |
| alts:SPIKE_DN:7d:long | 275 | -3.6585 | -7.0025 | -4.4569 | -2.87 | 0.0041 | -1.09 | -4.08 | -7.6649 | -3.9285 | 0 | None | None | da | odbaceno |
| commodities:BRK20:1w:short | 306 | -0.4255 | -0.3425 | -0.4566 | -2.91 | 0.00361 | -2.63 | -1.49 | -0.0526 | -0.6955 | 0 | None | None | da | odbaceno |
| alts:HIGH52:1w:long | 291 | -0.7372 | -0.8213 | -0.8358 | -2.93 | 0.00339 | -2.55 | -1.53 | -1.2257 | -1.0072 | 0 | None | None | da | odbaceno |
| alts:VOLUP:2w:long | 161 | -1.4272 | -1.5349 | -1.6054 | -2.96 | 0.00308 | -1.64 | -3.3 | -1.9176 | -1.6972 | 0 | None | None | da | odbaceno |
| commodities:SPIKE_UP:5d:long | 68 | -1.4847 | -1.7868 | -1.7628 | -3.01 | 0.00261 | -2.16 | -2.07 | -1.0348 | -1.7547 | 0 | None | None | da | odbaceno |
| stocks:SPIKE_UP:10d:short | 96 | -5.4657 | -1.3448 | -5.7067 | -3.02 | 0.00253 | -2.33 | -1.9 | 1.1315 | -5.7357 | - | - | - | da | odbaceno |
| commodities:VOLUP:1w:long | 306 | -0.4039 | -0.3437 | -0.4343 | -3.09 | 0.002 | -2.95 | -1.25 | -0.0079 | -0.6739 | 0 | None | None | da | odbaceno |
| commodities:BRK20:1w:long | 306 | -0.4245 | -0.4081 | -0.4545 | -3.2 | 0.00137 | -2.69 | -1.86 | -0.0641 | -0.6945 | 0 | None | None | da | odbaceno |
| commodities:VOLUP:1w:short | 306 | -0.4217 | -0.425 | -0.4485 | -3.21 | 0.00133 | -2.53 | -1.97 | -0.399 | -0.6917 | 0 | None | None | da | odbaceno |
| commodities:HIGH52:1w:long | 258 | -0.4308 | -0.3022 | -0.4532 | -3.39 | 0.0007 | -2.54 | -2.23 | -0.8042 | -0.7008 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_DN:28d:long | 37 | -18.6621 | -23.0738 | -21.899 | -3.58 | 0.00034 | -1.91 | -4.27 | -24.7481 | -18.9321 | 8 | 6.6442 | 0.53 | da | odbaceno |
| commodities:MOM12_1:1w:short | 258 | -0.5238 | -0.4089 | -0.5564 | -3.62 | 0.00029 | -3.15 | -1.85 | -0.9168 | -0.7938 | 0 | None | None | da | odbaceno |
| commodities:HIGH52:2w:short | 129 | -1.1865 | -0.8532 | -1.2656 | -3.65 | 0.00026 | -3.22 | -1.92 | -1.2577 | -1.4565 | 0 | None | None | da | odbaceno |
| alts:ATTN:1w:long | 319 | -1.0307 | -1.1176 | -1.1646 | -3.88 | 0.0001 | -1.96 | -4.12 | -2.4762 | -1.3007 | 0 | None | None | da | odbaceno |
| alts:ATTN:2w:long | 159 | -1.6145 | -1.7247 | -1.7155 | -3.91 | 9e-05 | -1.45 | -4.36 | -4.5441 | -1.8845 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_DN:14d:long | 70 | -11.1712 | -13.1454 | -12.059 | -4.2 | 3e-05 | -1.74 | -5.31 | -21.1159 | -11.4412 | 20 | -8.1952 | -2.6 | da | odbaceno |
| commodities:HIGH52:1w:short | 258 | -0.6519 | -0.6675 | -0.6765 | -4.36 | 1e-05 | -3.47 | -2.66 | -0.8444 | -0.9219 | 0 | None | None | da | odbaceno |
| crypto:REV5:2w:long | 161 | -2.2286 | -2.6325 | -2.3778 | -4.46 | 1e-05 | -2.62 | -4.37 | -3.7624 | -2.4986 | 137 | -1.2525 | -2.25 | da | odbaceno |
| alts:SPIKE_UP:7d:long | 321 | -2.9522 | -4.5583 | -3.1072 | -4.81 | 0.0 | -3.62 | -3.16 | -8.328 | -3.2222 | 0 | None | None | da | odbaceno |
| alts:VOLUP:1w:long | 323 | -1.1182 | -1.1802 | -1.1755 | -5.15 | 0.0 | -3.42 | -4.11 | -1.4376 | -1.3882 | 0 | None | None | da | odbaceno |
| crypto:REV5:1w:long | 323 | -1.446 | -1.5325 | -1.5215 | -5.66 | 0.0 | -4.2 | -3.92 | -2.3523 | -1.716 | 275 | -0.755 | -2.5 | da | odbaceno |
| alts:SPIKE_UP:3d:long | 323 | -2.7783 | -3.6808 | -2.9382 | -5.78 | 0.0 | -6.38 | -2.08 | -6.4114 | -3.0483 | 0 | None | None | da | odbaceno |

## Opisni slucaj: GME (vlasnikov ulaz 2026-10-03)

Gde je GME po svakoj rang-porodici na poslednjoj sveci pre ulaza (2026-10-02). Percentil 1.0 = najvise u univerzumu (od 72 clanova).

| porodica | ocena | percentil |
|---|---|---|
| MOM12_1 | -0.3149 | 0.113 |
| HIGH52 | 0.9074 | 0.69 |
| REV5 | -0.056 | 0.127 |
| VOLUP | 0.0326 | 0.831 |
| BRK20 | -0.0128 | 0.662 |
| LOWVOL | -0.0261 | 0.69 |
| ATTN | 1.4911 | 0.958 |

Dogadjaji u poslednjih 10 svecâ: nijedan.

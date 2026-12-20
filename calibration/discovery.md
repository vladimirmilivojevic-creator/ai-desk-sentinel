# Lovac: studija na sirem univerzumu (2026-12-20)

Univerzumi: stocks 71 instrumenata (2020-12-21 do 2026-12-18); crypto 415 instrumenata (2020-09-03 do 2026-12-19); alts 572 instrumenata (2020-09-03 do 2026-12-19); commodities 19 instrumenata (2020-12-21 do 2026-12-18).
Testova: 240 (rang-porodice x horizonti x noge, dogadjaji x horizonti x noge), FDR 10% preko svih. Trosak 0.23% po krugu (strogo 0.50%). Mera = prosecan neto prinos ODABRANE grupe minus prosek univerzuma; nepreklapajuci periodi; t preko perioda.
Status: kandidat 5, nagovestaj 14, odbaceno 211, premalo 10.

Izvedivost: kolone 'izvedivo' su isti test samo na simbolima koje Liquid ima SADA (pristrasno prema preziveloj listi); kandidat mora da bude pozitivan i tamo (t >= 1).

Ogranicenja (cita se pre brojeva): nema stopova u testu; ulaz je otvaranje sledece svece, a uzivo se ulazi sat-dva kasnije. Zato jedino 'potvrdjen' (posle prolaska unapred) ima ikakvu tezinu.
- stocks: spisak je prema SADASNJOJ listi Liquid-a (preziveli i popularni), pa su istorijski rezultati verovatno prelepi.
- crypto: clanstvo je point-in-time (prvih 40 po prometu na dan, ukljucuje i kasnije ugasene kovanice), ali se trguje samo kovanicama koje Liquid sada ima; podaci su Binance spot, ne Liquid; uzivo se ulazi sat-dva posle otvaranja dnevne svece (dodato 0.10% troska).
- alts: tanje knjige i veci skokovi nego kod velikih kovanica (dodato 0.20% troska); mnoge kovanice nemaju HL trziste, pa se trguje samo delom studiranog skupa; skokovi su cesto vesti (listing, partnerstvo) koje podaci cene i obima ne mogu da predvide, pa je pitanje samo da li se posle prvog skoka isplati pratiti ili obrnuto; podaci su Binance spot, ne Liquid.
- commodities: Yahoo futures serije NISU ispravljene za zamenu ugovora (skokovi pri roll-u), pa je rezultat zasumljen i dodato je 0.15% troska; platinum, paladijum i aluminijum nisu u studiji (Yahoo nema obim).

## Svi testovi, poredjani po t

| pravilo | n | neto % | medijana % | bez najboljeg % | t | p | t prvi deo | t zadnji deo | zadnjih 270 d % | strogi trosak % | izvedivo n | izvedivo neto % | izvedivo t | FDR | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crypto:BRK20:2w:short | 161 | 3.1541 | 3.4346 | 3.0116 | 5.93 | 0.0 | 3.6 | 4.99 | 5.1408 | 2.8841 | 152 | 0.3324 | 0.42 | da | nagovestaj |
| crypto:BRK20:1w:short | 323 | 1.517 | 1.6507 | 1.4406 | 5.3 | 0.0 | 3.43 | 4.43 | 2.4457 | 1.247 | 306 | 0.4203 | 1.25 | da | kandidat |
| crypto:LOWVOL:2w:short | 159 | 3.4928 | 3.3845 | 3.2976 | 4.84 | 0.0 | 2.51 | 4.88 | 9.438 | 3.2228 | 151 | -0.5044 | -0.51 | da | nagovestaj |
| crypto:BRK20:4w:short | 80 | 5.1263 | 4.3084 | 4.6721 | 4.43 | 1e-05 | 2.05 | 4.97 | 9.3799 | 4.8563 | 75 | 1.7623 | 1.31 | da | kandidat |
| alts:SPIKE_UP:3d:short | 322 | 1.9465 | 2.8237 | 1.838 | 4.04 | 5e-05 | 4.75 | 1.19 | 5.1443 | 1.6765 | 2 | None | None | da | kandidat |
| crypto:SPIKE_DN:14d:short | 70 | 10.2163 | 12.058 | 9.2638 | 3.84 | 0.00012 | 1.56 | 4.81 | 18.8683 | 9.9463 | 26 | 3.0015 | 0.86 | da | kandidat |
| crypto:LOWVOL:1w:short | 318 | 1.4358 | 1.6011 | 1.3675 | 3.67 | 0.00024 | 1.56 | 4.81 | 4.1648 | 1.1658 | 303 | -0.5129 | -0.99 | da | nagovestaj |
| alts:SPIKE_UP:7d:short | 320 | 2.0501 | 3.6966 | 1.9204 | 3.34 | 0.00084 | 2.48 | 2.22 | 7.2373 | 1.7801 | 2 | None | None | da | kandidat |
| crypto:SPIKE_DN:28d:short | 36 | 17.8236 | 19.6162 | 16.3448 | 3.33 | 0.00087 | 1.66 | 4.21 | 24.031 | 17.5536 | 11 | 4.7873 | 1.43 | da | nagovestaj |
| crypto:LOWVOL:4w:short | 79 | 4.3982 | 4.7955 | 3.9258 | 3.01 | 0.00261 | 1.07 | 4.37 | 13.7685 | 4.1282 | 74 | -1.3515 | -0.61 | da | nagovestaj |
| alts:LOWVOL:4w:long | 79 | 2.1623 | 1.0111 | 1.7851 | 2.98 | 0.00288 | 2.6 | 1.58 | -0.5127 | 1.8923 | 1 | None | None | da | nagovestaj |
| crypto:BRK20:2w:long | 161 | 1.6632 | 1.1878 | 1.4357 | 2.93 | 0.00339 | 2.69 | 1.24 | 0.3601 | 1.3932 | 152 | -0.2101 | -0.31 | da | nagovestaj |
| stocks:SPIKE_UP:10d:long | 96 | 4.9818 | 1.519 | 3.7886 | 2.76 | 0.00578 | 2.1 | 1.76 | -1.7664 | 4.7118 | - | - | - | da | nagovestaj |
| crypto:LOWVOL:2w:long | 159 | 1.2329 | 1.5536 | 1.1222 | 2.73 | 0.00633 | 0.75 | 4.15 | 2.5454 | 0.9629 | 151 | -0.6847 | -1.08 | da | nagovestaj |
| crypto:SPIKE_DN:7d:short | 130 | 4.9674 | 6.3693 | 4.452 | 2.48 | 0.01314 | 0.82 | 2.68 | 9.8787 | 4.6974 | 44 | -2.7848 | -0.76 | da | nagovestaj |
| crypto:LOWVOL:4w:long | 79 | 2.8832 | 4.1021 | 2.5695 | 2.37 | 0.01779 | 0.55 | 4.39 | 3.5724 | 2.6132 | 74 | -0.1603 | -0.09 | da | nagovestaj |
| alts:SPIKE_DN:7d:short | 274 | 2.7621 | 6.1286 | 2.4835 | 2.16 | 0.03077 | 0.67 | 3.32 | 5.8742 | 2.4921 | 0 | None | None | ne | nagovestaj |
| crypto:SPIKE_UP:7d:short | 221 | 1.9965 | 3.0381 | 1.8094 | 2.0 | 0.0455 | -0.04 | 3.98 | 5.7964 | 1.7265 | 121 | 1.8977 | 1.82 | ne | nagovestaj |
| crypto:LOWVOL:1w:long | 318 | 0.53 | 0.5916 | 0.4483 | 1.96 | 0.05 | 0.7 | 2.43 | 0.9469 | 0.26 | 303 | -0.4208 | -1.33 | ne | nagovestaj |
| alts:LOWVOL:4w:short | 79 | 1.8557 | 1.7186 | 1.6125 | 1.9 | 0.05743 | 0.22 | 3.52 | 3.2518 | 1.5857 | 1 | None | None | ne | odbaceno |
| alts:SPIKE_UP:14d:short | 159 | 2.1685 | 6.1115 | 1.9497 | 1.61 | 0.1074 | 1.9 | 0.3 | 5.9472 | 1.8985 | 2 | None | None | ne | odbaceno |
| stocks:VOLUP:4w:long | 76 | 1.0989 | -0.0068 | 0.6818 | 1.53 | 0.12602 | 1.84 | 0.57 | -1.2293 | 0.8289 | - | - | - | ne | odbaceno |
| crypto:VOLUP:4w:short | 80 | 1.5222 | 1.0824 | 1.1872 | 1.49 | 0.13622 | 0.96 | 1.39 | 1.2835 | 1.2522 | 75 | -1.7898 | -1.17 | ne | odbaceno |
| stocks:MOM12_1:4w:long | 64 | 1.4275 | 0.9941 | 1.0367 | 1.43 | 0.15272 | 0.82 | 1.16 | -0.4686 | 1.1575 | - | - | - | ne | odbaceno |
| crypto:MOM12_1:2w:short | 145 | 0.7958 | 1.2938 | 0.6237 | 1.43 | 0.15272 | 0.3 | 2.0 | 1.0766 | 0.5258 | 130 | 0.4692 | 0.75 | ne | odbaceno |
| crypto:HIGH_BRK:7d:short | 110 | 2.7502 | 2.6476 | 2.1388 | 1.42 | 0.15561 | 1.98 | -0.04 | 11.5991 | 2.4802 | 65 | -4.3223 | -2.4 | ne | odbaceno |
| alts:LOWVOL:2w:long | 159 | 0.6101 | 0.3326 | 0.3486 | 1.39 | 0.16453 | 0.75 | 1.67 | 0.2089 | 0.3401 | 2 | None | None | ne | odbaceno |
| crypto:HIGH52:2w:short | 145 | 0.7653 | 0.5782 | 0.6012 | 1.36 | 0.17383 | 0.72 | 1.27 | 1.1169 | 0.4953 | 130 | 0.6245 | 0.89 | ne | odbaceno |
| commodities:SPIKE_UP:5d:short | 67 | 0.6719 | 1.0135 | 0.5336 | 1.35 | 0.17702 | 0.98 | 0.91 | -0.1245 | 0.4019 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:4w:short | 72 | 1.5142 | 3.1999 | 1.2447 | 1.3 | 0.1936 | 0.21 | 2.52 | 3.8286 | 1.2442 | 64 | 1.0017 | 0.78 | ne | odbaceno |
| alts:LOWVOL:2w:short | 159 | 0.686 | 1.106 | 0.5621 | 1.27 | 0.20408 | -0.36 | 2.95 | 1.3643 | 0.416 | 2 | None | None | ne | odbaceno |
| stocks:VOLUP:2w:long | 153 | 0.3776 | 0.0774 | 0.2694 | 1.21 | 0.22628 | 1.18 | 0.58 | 0.5139 | 0.1076 | - | - | - | ne | odbaceno |
| stocks:SPIKE_UP:5d:long | 202 | 0.9267 | 0.2177 | 0.5859 | 1.2 | 0.23014 | 1.02 | 0.65 | -0.5329 | 0.6567 | - | - | - | ne | odbaceno |
| crypto:SPIKE_UP:14d:short | 110 | 2.0113 | 2.1995 | 1.5008 | 1.2 | 0.23014 | -0.1 | 2.06 | 3.3359 | 1.7413 | 55 | 0.4751 | 0.23 | ne | odbaceno |
| stocks:MOM12_1:2w:long | 129 | 0.516 | 0.2995 | 0.3743 | 1.12 | 0.26271 | 0.75 | 0.83 | 0.3234 | 0.246 | - | - | - | ne | odbaceno |
| crypto:ATTN:2w:short | 159 | 0.5592 | 0.0704 | 0.4223 | 1.12 | 0.26271 | 0.34 | 1.9 | -0.0349 | 0.2892 | 151 | 0.036 | 0.05 | ne | odbaceno |
| crypto:VOLUP:2w:short | 161 | 0.5883 | 1.0214 | 0.414 | 1.09 | 0.27571 | 0.93 | 0.56 | 2.6866 | 0.3183 | 152 | -1.6435 | -2.15 | ne | odbaceno |
| crypto:BRK20:1w:long | 323 | 0.3968 | 0.3721 | 0.2554 | 1.07 | 0.28462 | 0.92 | 0.55 | -0.835 | 0.1268 | 306 | -0.332 | -1.0 | ne | odbaceno |
| alts:HIGH_BRK:14d:short | 79 | 2.843 | 2.3398 | 2.0807 | 1.05 | 0.29372 | 0.17 | 1.26 | 10.1101 | 2.573 | 1 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:20d:short | 43 | 2.1809 | 3.6257 | 1.5892 | 1.03 | 0.30301 | 0.9 | 0.54 | 6.7673 | 1.9109 | - | - | - | ne | odbaceno |
| crypto:HIGH52:4w:short | 72 | 1.2653 | 2.3369 | 0.9543 | 1.02 | 0.30773 | 0.12 | 1.92 | 4.1755 | 0.9953 | 64 | 1.3345 | 1.02 | ne | odbaceno |
| crypto:HIGH52:2w:long | 145 | 0.5736 | 0.4479 | 0.3676 | 1.0 | 0.31731 | 0.92 | 0.41 | -1.0383 | 0.3036 | 130 | -0.4304 | -0.68 | ne | odbaceno |
| stocks:SPIKE_DN:5d:short | 179 | 0.5557 | 1.3667 | 0.3384 | 0.99 | 0.32217 | 0.6 | 0.86 | -0.3271 | 0.2857 | - | - | - | ne | odbaceno |
| commodities:SPIKE_DN:20d:short | 16 | 1.5855 | 2.1969 | 0.8201 | 0.96 | None | 0.29 | 1.7 | 4.9055 | 1.3155 | 0 | None | None | ne | premalo |
| alts:BRK20:4w:short | 80 | 0.9122 | 0.0093 | 0.3682 | 0.9 | 0.36812 | 0.46 | 1.29 | -1.5759 | 0.6422 | 1 | None | None | ne | odbaceno |
| crypto:BRK20:4w:long | 80 | 1.0375 | 2.5224 | 0.6442 | 0.84 | 0.40091 | -0.06 | 1.78 | -0.8837 | 0.7675 | 75 | 0.4394 | 0.23 | ne | odbaceno |
| alts:LOWVOL:1w:short | 318 | 0.2214 | 0.3401 | 0.1781 | 0.84 | 0.40091 | -1.52 | 3.54 | 1.3195 | -0.0486 | 4 | -1.0617 | -0.36 | ne | odbaceno |
| stocks:SPIKE_UP:20d:long | 49 | 2.1634 | 0.5166 | 0.6305 | 0.76 | 0.44725 | 1.23 | -0.31 | -12.1968 | 1.8934 | - | - | - | ne | odbaceno |
| alts:ATTN:4w:short | 79 | 0.716 | 0.8724 | 0.2726 | 0.76 | 0.44725 | 0.51 | 0.85 | 2.1485 | 0.446 | 1 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:10d:long | 20 | 0.8672 | 0.7545 | 0.1775 | 0.74 | None | 0.73 | 0.23 | -0.2803 | 0.5972 | 0 | None | None | ne | premalo |
| crypto:REV5:4w:short | 80 | 1.1214 | 1.6261 | 0.6891 | 0.73 | 0.46539 | 1.12 | -0.48 | 5.9862 | 0.8514 | 75 | -1.187 | -0.56 | ne | odbaceno |
| crypto:HIGH_BRK:14d:short | 59 | 2.5727 | 4.0441 | 1.284 | 0.73 | 0.46539 | 0.62 | 0.39 | 8.687 | 2.3027 | 34 | -5.305 | -1.68 | ne | odbaceno |
| stocks:HIGH_BRK:10d:long | 69 | 0.8514 | 0.0225 | 0.2803 | 0.65 | 0.51569 | 0.52 | 0.39 | 1.5766 | 0.5814 | - | - | - | ne | odbaceno |
| crypto:ATTN:1w:short | 319 | 0.1784 | 0.2946 | 0.118 | 0.62 | 0.53526 | -0.45 | 2.18 | 0.0846 | -0.0916 | 304 | -0.3272 | -0.8 | ne | odbaceno |
| commodities:ATTN:4w:short | 74 | 0.316 | -0.4926 | 0.0543 | 0.61 | 0.54186 | -0.15 | 0.9 | 4.1016 | 0.046 | 0 | None | None | ne | odbaceno |
| alts:SPIKE_DN:14d:short | 134 | 1.6486 | 6.5421 | 1.3344 | 0.57 | 0.56868 | 2.19 | -0.3 | 7.7149 | 1.3786 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:28d:short | 53 | 2.0128 | 5.9057 | 0.2381 | 0.52 | 0.60306 | -1.3 | 2.44 | 11.2471 | 1.7428 | 21 | 4.7809 | 1.25 | ne | odbaceno |
| commodities:HIGH_BRK:20d:long | 9 | 0.6528 | 1.3042 | -0.1052 | 0.52 | None | 0.16 | 0.55 | None | 0.3828 | 0 | None | None | ne | premalo |
| crypto:MOM12_1:1w:short | 291 | 0.1224 | 0.2527 | 0.0731 | 0.46 | 0.64552 | 0.14 | 0.56 | -0.4578 | -0.1476 | 262 | -0.0231 | -0.08 | ne | odbaceno |
| commodities:BRK20:4w:short | 76 | 0.2673 | -0.0493 | 0.0145 | 0.45 | 0.65271 | 0.8 | -0.1 | -1.619 | -0.0027 | 0 | None | None | ne | odbaceno |
| alts:VOLUP:4w:short | 80 | 0.2962 | 0.3645 | 0.0723 | 0.42 | 0.67449 | -0.26 | 1.19 | 2.3782 | 0.0262 | 1 | None | None | ne | odbaceno |
| alts:BRK20:4w:long | 80 | 0.4613 | -0.2257 | -0.2267 | 0.42 | 0.67449 | 0.86 | -0.74 | 0.5183 | 0.1913 | 1 | None | None | ne | odbaceno |
| commodities:SPIKE_UP:10d:short | 34 | 0.475 | 1.5005 | 0.1242 | 0.39 | 0.69654 | 0.84 | -0.03 | 2.2592 | 0.205 | 0 | None | None | ne | odbaceno |
| crypto:HIGH52:4w:long | 72 | 0.4821 | 0.4927 | -0.1205 | 0.36 | 0.71885 | 0.38 | 0.08 | -1.8036 | 0.2121 | 64 | -1.3934 | -0.85 | ne | odbaceno |
| alts:ATTN:2w:short | 159 | 0.1484 | -0.025 | -0.0693 | 0.35 | 0.72634 | 0.26 | 0.25 | -0.8468 | -0.1216 | 2 | None | None | ne | odbaceno |
| stocks:MOM12_1:1w:long | 260 | 0.0665 | 0.1427 | 0.0155 | 0.29 | 0.77182 | 0.18 | 0.23 | -0.0619 | -0.2035 | - | - | - | ne | odbaceno |
| alts:SPIKE_DN:3d:short | 275 | 0.417 | 3.719 | 0.2267 | 0.29 | 0.77182 | 0.15 | 0.33 | 0.5992 | 0.147 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:5d:short | 136 | 0.1874 | 0.0511 | -0.1362 | 0.27 | 0.78716 | -0.27 | 0.6 | 0.1082 | -0.0826 | - | - | - | ne | odbaceno |
| stocks:HIGH_BRK:20d:short | 35 | 0.5616 | -0.1228 | -0.5904 | 0.27 | 0.78716 | 0.24 | 0.12 | -5.0276 | 0.2916 | - | - | - | ne | odbaceno |
| stocks:BRK20:4w:long | 76 | 0.1616 | 0.1863 | 0.0189 | 0.26 | 0.79486 | 0.3 | 0.09 | -0.2515 | -0.1084 | - | - | - | ne | odbaceno |
| stocks:SPIKE_DN:10d:short | 86 | 0.379 | 1.3674 | -0.0738 | 0.22 | 0.82587 | -0.72 | 1.68 | 5.1146 | 0.109 | - | - | - | ne | odbaceno |
| stocks:MOM12_1:4w:short | 64 | 0.1359 | 0.2429 | -0.0101 | 0.19 | 0.84931 | -0.36 | 0.9 | 2.0297 | -0.1341 | - | - | - | ne | odbaceno |
| stocks:REV5:4w:long | 77 | 0.2617 | -0.4706 | -0.9163 | 0.19 | 0.84931 | 0.59 | -0.93 | -0.742 | -0.0083 | - | - | - | ne | odbaceno |
| crypto:HIGH_BRK:28d:short | 27 | 1.5421 | 6.4546 | -0.7636 | 0.19 | None | 0.16 | 0.1 | 13.6033 | 1.2721 | 15 | -7.4489 | -1.0 | ne | premalo |
| alts:REV5:1w:short | 323 | 0.0381 | 0.1664 | -0.0232 | 0.15 | 0.88076 | -0.29 | 0.69 | 1.6838 | -0.2319 | 5 | 7.1561 | 2.96 | ne | odbaceno |
| commodities:SPIKE_DN:5d:long | 62 | 0.0709 | 0.2862 | -0.1494 | 0.13 | 0.89657 | -0.61 | 0.6 | -0.2672 | -0.1991 | 0 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:5d:short | 42 | 0.0689 | -0.2933 | -0.3474 | 0.11 | 0.91241 | -0.93 | 0.67 | 0.9033 | -0.2011 | 0 | None | None | ne | odbaceno |
| crypto:HIGH52:1w:short | 291 | 0.0242 | 0.5848 | -0.0278 | 0.09 | 0.92829 | 0.24 | -0.13 | -0.5689 | -0.2458 | 262 | 0.1447 | 0.46 | ne | odbaceno |
| crypto:ATTN:4w:short | 79 | 0.089 | 0.8914 | -0.1878 | 0.09 | 0.92829 | -0.71 | 1.78 | 0.6402 | -0.181 | 74 | -1.4819 | -0.88 | ne | odbaceno |
| alts:HIGH_BRK:7d:long | 158 | 0.0803 | -3.0217 | -0.8416 | 0.04 | 0.96809 | 0.41 | -0.31 | -0.1762 | -0.1897 | 1 | None | None | ne | odbaceno |
| stocks:ATTN:2w:long | 149 | -0.0067 | 0.0681 | -0.0795 | -0.03 | 0.97607 | 0.07 | -0.13 | -0.2424 | -0.2767 | - | - | - | ne | odbaceno |
| alts:BRK20:1w:short | 323 | -0.0056 | -0.0776 | -0.0656 | -0.03 | 0.97607 | -0.64 | 0.88 | 0.5044 | -0.2756 | 5 | -6.1645 | -1.1 | ne | odbaceno |
| commodities:SPIKE_UP:20d:short | 21 | -0.2368 | 1.5731 | -0.7775 | -0.1 | None | 3.22 | -1.17 | -2.2635 | -0.5068 | 0 | None | None | ne | premalo |
| crypto:VOLUP:1w:short | 323 | -0.0315 | 0.487 | -0.0821 | -0.11 | 0.91241 | 0.06 | -0.26 | 0.7826 | -0.3015 | 306 | -0.7715 | -2.24 | ne | odbaceno |
| crypto:MOM12_1:4w:long | 72 | -0.1769 | -1.5434 | -0.6226 | -0.14 | 0.88866 | 0.14 | -0.51 | -2.28 | -0.4469 | 64 | 0.0502 | 0.03 | ne | odbaceno |
| alts:LOWVOL:1w:long | 318 | -0.0275 | 0.1118 | -0.0944 | -0.14 | 0.88866 | -1.62 | 2.41 | 0.3796 | -0.2975 | 4 | -4.277 | -0.56 | ne | odbaceno |
| alts:HIGH_BRK:3d:short | 158 | -0.2327 | 0.5323 | -0.5118 | -0.17 | 0.86501 | -0.63 | 0.38 | 6.8352 | -0.5027 | 1 | None | None | ne | odbaceno |
| crypto:REV5:1w:short | 323 | -0.0764 | 0.3331 | -0.1413 | -0.2 | 0.84148 | -0.82 | 1.4 | 1.5514 | -0.3464 | 306 | -0.1763 | -0.53 | ne | odbaceno |
| commodities:SPIKE_UP:20d:long | 21 | -0.5232 | -2.3331 | -2.6576 | -0.22 | None | -3.84 | 1.02 | 1.5035 | -0.7932 | 0 | None | None | ne | premalo |
| alts:REV5:2w:short | 161 | -0.1228 | 0.7363 | -0.2433 | -0.23 | 0.81809 | -0.62 | 0.56 | 1.9627 | -0.3928 | 2 | None | None | ne | odbaceno |
| alts:VOLUP:4w:long | 80 | -0.2478 | -0.07 | -0.8951 | -0.23 | 0.81809 | 0.05 | -0.71 | 0.384 | -0.5178 | 1 | None | None | ne | odbaceno |
| stocks:REV5:1w:long | 311 | -0.0405 | -0.2376 | -0.076 | -0.25 | 0.80259 | 0.17 | -0.52 | 0.1296 | -0.3105 | - | - | - | ne | odbaceno |
| stocks:MOM12_1:2w:short | 129 | -0.0935 | -0.2301 | -0.1665 | -0.26 | 0.79486 | -0.65 | 0.48 | 0.9115 | -0.3635 | - | - | - | ne | odbaceno |
| commodities:SPIKE_DN:10d:short | 36 | -0.193 | 0.8118 | -0.5102 | -0.26 | 0.79486 | -0.66 | 0.63 | 1.3328 | -0.463 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:28d:long | 27 | -2.2021 | -7.1146 | -7.6674 | -0.27 | None | -0.22 | -0.15 | -14.2633 | -2.4721 | 15 | 6.7889 | 0.91 | ne | premalo |
| commodities:REV5:2w:long | 155 | -0.0866 | -0.0312 | -0.1881 | -0.3 | 0.76418 | -0.68 | 0.28 | -0.4292 | -0.3566 | 0 | None | None | ne | odbaceno |
| stocks:REV5:4w:short | 77 | -0.2287 | -0.5655 | -0.4701 | -0.31 | 0.75656 | 0.33 | -0.65 | 3.925 | -0.4987 | - | - | - | ne | odbaceno |
| stocks:BRK20:1w:long | 308 | -0.0545 | 0.0993 | -0.0988 | -0.36 | 0.71885 | -0.02 | -0.47 | -0.2301 | -0.3245 | - | - | - | ne | odbaceno |
| stocks:ATTN:1w:short | 300 | -0.0413 | 0.0988 | -0.0685 | -0.36 | 0.71885 | -0.15 | -0.37 | 0.1661 | -0.3113 | - | - | - | ne | odbaceno |
| crypto:REV5:2w:short | 161 | -0.2166 | 0.2227 | -0.3893 | -0.36 | 0.71885 | -0.63 | 0.36 | 3.0445 | -0.4866 | 152 | -0.1078 | -0.17 | ne | odbaceno |
| commodities:LOWVOL:4w:short | 74 | -0.2647 | -0.026 | -0.5131 | -0.39 | 0.69654 | 0.26 | -0.76 | -1.7954 | -0.5347 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:1w:long | 300 | -0.0489 | -0.1284 | -0.0787 | -0.4 | 0.68916 | -0.35 | -0.22 | 0.1365 | -0.3189 | - | - | - | ne | odbaceno |
| alts:VOLUP:2w:short | 161 | -0.1611 | 0.0072 | -0.2663 | -0.41 | 0.68181 | 0.04 | -0.75 | 0.6353 | -0.4311 | 2 | None | None | ne | odbaceno |
| stocks:BRK20:2w:long | 153 | -0.1137 | 0.004 | -0.1672 | -0.44 | 0.65994 | -0.96 | 0.19 | -0.4311 | -0.3837 | - | - | - | ne | odbaceno |
| alts:HIGH_BRK:7d:short | 158 | -0.9403 | 2.1617 | -1.2608 | -0.46 | 0.64552 | -0.79 | 0.09 | -0.6838 | -1.2103 | 1 | None | None | ne | odbaceno |
| commodities:MOM12_1:4w:long | 64 | -0.3282 | -0.1827 | -0.5077 | -0.46 | 0.64552 | -0.29 | -0.35 | -2.0188 | -0.5982 | 0 | None | None | ne | odbaceno |
| alts:HIGH_BRK:3d:long | 158 | -0.6273 | -1.3923 | -0.9921 | -0.47 | 0.63836 | 0.09 | -0.75 | -7.6952 | -0.8973 | 1 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:10d:long | 86 | -0.839 | -1.8274 | -1.8523 | -0.48 | 0.63123 | 0.54 | -1.9 | -5.5746 | -1.109 | - | - | - | ne | odbaceno |
| stocks:HIGH_BRK:20d:long | 35 | -1.0216 | -0.3372 | -1.6209 | -0.5 | 0.61708 | -0.39 | -0.31 | 4.5676 | -1.2916 | - | - | - | ne | odbaceno |
| stocks:HIGH52:4w:long | 64 | -0.3274 | -0.216 | -0.5014 | -0.51 | 0.61005 | -1.38 | 0.59 | 2.5504 | -0.5974 | - | - | - | ne | odbaceno |
| stocks:VOLUP:4w:short | 76 | -0.3186 | -0.0518 | -0.5249 | -0.52 | 0.60306 | 0.22 | -0.84 | -1.796 | -0.5886 | - | - | - | ne | odbaceno |
| alts:REV5:2w:long | 161 | -0.2359 | -0.7683 | -0.3993 | -0.6 | 0.54851 | 0.54 | -2.85 | -0.6592 | -0.5059 | 2 | None | None | ne | odbaceno |
| stocks:VOLUP:1w:long | 308 | -0.103 | -0.1772 | -0.1462 | -0.62 | 0.53526 | -0.35 | -0.53 | -0.0779 | -0.373 | - | - | - | ne | odbaceno |
| commodities:ATTN:4w:long | 74 | -0.3322 | -0.4985 | -0.4546 | -0.67 | 0.50286 | -0.7 | -0.26 | 1.7643 | -0.6022 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:28d:long | 53 | -2.6728 | -6.5657 | -4.0773 | -0.69 | 0.49019 | 1.16 | -2.56 | -11.9071 | -2.9428 | 21 | -5.4409 | -1.42 | ne | odbaceno |
| stocks:REV5:2w:long | 155 | -0.2471 | -0.6616 | -0.3508 | -0.72 | 0.47152 | 0.55 | -1.78 | -1.2274 | -0.5171 | - | - | - | ne | odbaceno |
| alts:MOM12_1:4w:long | 72 | -0.6503 | -0.2585 | -0.9827 | -0.72 | 0.47152 | -0.46 | -0.56 | -2.5587 | -0.9203 | 1 | None | None | ne | odbaceno |
| commodities:REV5:4w:short | 77 | -0.4098 | 0.2358 | -0.6058 | -0.72 | 0.47152 | -0.35 | -0.63 | -0.4083 | -0.6798 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:2w:long | 145 | -0.4422 | -0.4918 | -0.6745 | -0.73 | 0.46539 | -1.0 | -0.07 | -1.422 | -0.7122 | 130 | 0.0199 | 0.03 | ne | odbaceno |
| alts:BRK20:2w:short | 161 | -0.3 | -0.2213 | -0.474 | -0.73 | 0.46539 | -1.12 | 0.59 | -0.3174 | -0.57 | 2 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:10d:long | 36 | -0.567 | -1.5718 | -0.9518 | -0.77 | 0.4413 | -0.03 | -1.49 | -2.0928 | -0.837 | 0 | None | None | ne | odbaceno |
| commodities:ATTN:2w:long | 149 | -0.1939 | -0.2349 | -0.2381 | -0.82 | 0.41222 | -1.13 | -0.01 | 0.7667 | -0.4639 | 0 | None | None | ne | odbaceno |
| commodities:LOWVOL:4w:long | 74 | -0.3732 | -0.0905 | -0.5106 | -0.84 | 0.40091 | -0.51 | -0.66 | -0.6227 | -0.6432 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:2w:short | 153 | -0.3272 | -0.2049 | -0.3967 | -0.85 | 0.39533 | -0.65 | -0.55 | 0.0405 | -0.5972 | - | - | - | ne | odbaceno |
| crypto:HIGH52:1w:long | 291 | -0.2735 | -0.2516 | -0.3612 | -0.85 | 0.39533 | -0.49 | -0.77 | -1.6165 | -0.5435 | 262 | -0.3953 | -1.19 | ne | odbaceno |
| alts:SPIKE_DN:14d:long | 134 | -2.5086 | -7.4021 | -5.0494 | -0.86 | 0.38979 | -2.65 | 0.17 | -8.5749 | -2.7786 | 0 | None | None | ne | odbaceno |
| alts:SPIKE_DN:3d:long | 275 | -1.277 | -4.579 | -2.3433 | -0.88 | 0.37886 | -0.56 | -0.82 | -1.4592 | -1.547 | 0 | None | None | ne | odbaceno |
| commodities:MOM12_1:2w:long | 129 | -0.3021 | -0.1772 | -0.3741 | -0.88 | 0.37886 | -0.55 | -0.69 | -1.0189 | -0.5721 | 0 | None | None | ne | odbaceno |
| stocks:HIGH52:2w:long | 129 | -0.275 | -0.275 | -0.3325 | -0.9 | 0.36812 | -1.89 | 0.57 | 0.2143 | -0.545 | - | - | - | ne | odbaceno |
| stocks:SPIKE_UP:20d:short | 49 | -2.6234 | -0.9766 | -3.3175 | -0.92 | 0.35757 | -1.35 | 0.2 | 11.7368 | -2.8934 | - | - | - | ne | odbaceno |
| crypto:HIGH_BRK:14d:long | 59 | -3.2327 | -4.7041 | -4.7571 | -0.92 | 0.35757 | -0.77 | -0.51 | -9.347 | -3.5027 | 34 | 4.645 | 1.47 | ne | odbaceno |
| stocks:MOM12_1:1w:short | 260 | -0.1687 | -0.0174 | -0.1981 | -0.94 | 0.34722 | -1.09 | -0.04 | 0.3795 | -0.4387 | - | - | - | ne | odbaceno |
| stocks:HIGH_BRK:5d:long | 136 | -0.6474 | -0.5111 | -0.885 | -0.94 | 0.34722 | -0.33 | -0.96 | -0.5682 | -0.9174 | - | - | - | ne | odbaceno |
| stocks:ATTN:2w:short | 149 | -0.2425 | -0.3175 | -0.2984 | -0.97 | 0.33205 | -0.12 | -1.52 | -0.253 | -0.5125 | - | - | - | ne | odbaceno |
| alts:MOM12_1:2w:long | 145 | -0.4302 | -0.2939 | -0.5934 | -0.99 | 0.32217 | -0.23 | -1.41 | -2.2426 | -0.7002 | 2 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:10d:short | 69 | -1.3114 | -0.4825 | -1.7504 | -1.0 | 0.31731 | -0.79 | -0.6 | -2.0366 | -1.5814 | - | - | - | ne | odbaceno |
| commodities:SPIKE_UP:10d:long | 34 | -1.235 | -2.2605 | -1.8569 | -1.02 | 0.30773 | -1.57 | -0.26 | -3.0192 | -1.505 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:4w:short | 74 | -0.5099 | -0.359 | -0.6337 | -1.04 | 0.29834 | -0.35 | -1.09 | -0.0619 | -0.7799 | - | - | - | ne | odbaceno |
| alts:REV5:4w:long | 80 | -0.7419 | -1.1187 | -1.0503 | -1.05 | 0.29372 | 0.07 | -1.96 | -0.5892 | -1.0119 | 1 | None | None | ne | odbaceno |
| alts:MOM12_1:2w:short | 145 | -0.4689 | 0.2394 | -0.5499 | -1.07 | 0.28462 | -1.13 | -0.19 | -0.7314 | -0.7389 | 2 | None | None | ne | odbaceno |
| commodities:LOWVOL:2w:short | 149 | -0.4104 | -0.1498 | -0.5275 | -1.09 | 0.27571 | -0.14 | -1.3 | -0.9015 | -0.6804 | 0 | None | None | ne | odbaceno |
| commodities:ATTN:2w:short | 149 | -0.2844 | -0.3355 | -0.3534 | -1.12 | 0.26271 | -1.81 | 0.17 | 0.7369 | -0.5544 | 0 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:20d:short | 9 | -1.4128 | -2.0642 | -2.2976 | -1.12 | None | -0.59 | -0.92 | None | -1.6828 | 0 | None | None | ne | premalo |
| stocks:VOLUP:2w:short | 153 | -0.3806 | -0.14 | -0.4578 | -1.15 | 0.25014 | -0.94 | -0.68 | -0.1309 | -0.6506 | - | - | - | ne | odbaceno |
| stocks:ATTN:4w:long | 74 | -0.55 | -0.911 | -0.6714 | -1.22 | 0.22246 | -2.06 | 0.48 | -0.7929 | -0.82 | - | - | - | ne | odbaceno |
| commodities:LOWVOL:2w:long | 149 | -0.2701 | -0.1872 | -0.3192 | -1.23 | 0.2187 | -0.76 | -0.97 | -0.1434 | -0.5401 | 0 | None | None | ne | odbaceno |
| stocks:HIGH52:4w:short | 64 | -1.3391 | 0.3528 | -1.6039 | -1.24 | 0.21498 | -1.59 | -0.12 | 4.6079 | -1.6091 | - | - | - | ne | odbaceno |
| stocks:SPIKE_DN:20d:long | 43 | -2.6409 | -4.0857 | -3.6663 | -1.24 | 0.21498 | -1.08 | -0.67 | -7.2273 | -2.9109 | - | - | - | ne | odbaceno |
| alts:MOM12_1:4w:short | 72 | -1.2373 | 0.5401 | -1.4553 | -1.27 | 0.20408 | -0.89 | -0.92 | -0.8061 | -1.5073 | 1 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:5d:long | 42 | -0.8289 | -0.4667 | -1.0444 | -1.31 | 0.1902 | -0.48 | -1.24 | -1.6633 | -1.0989 | 0 | None | None | ne | odbaceno |
| crypto:VOLUP:2w:long | 161 | -0.7989 | -1.3898 | -0.9954 | -1.32 | 0.18684 | -0.75 | -1.2 | 0.2001 | -1.0689 | 152 | -0.6784 | -0.97 | ne | odbaceno |
| crypto:ATTN:2w:long | 159 | -0.8946 | -0.8493 | -1.1292 | -1.32 | 0.18684 | -0.73 | -1.34 | -4.447 | -1.1646 | 151 | 0.9926 | 1.51 | ne | odbaceno |
| stocks:BRK20:1w:short | 308 | -0.249 | 0.071 | -0.2873 | -1.34 | 0.18025 | -0.54 | -1.33 | -0.5631 | -0.519 | - | - | - | ne | odbaceno |
| alts:REV5:4w:short | 80 | -1.7293 | -1.3164 | -2.0789 | -1.34 | 0.18025 | -1.22 | -0.57 | 0.8795 | -1.9993 | 1 | None | None | ne | odbaceno |
| commodities:HIGH52:4w:long | 64 | -0.716 | -0.2875 | -0.8547 | -1.35 | 0.17702 | -0.16 | -1.56 | -2.6964 | -0.986 | 0 | None | None | ne | odbaceno |
| commodities:HIGH52:4w:short | 64 | -0.7908 | -0.8613 | -1.0341 | -1.35 | 0.17702 | -1.77 | 0.06 | -0.4073 | -1.0608 | 0 | None | None | ne | odbaceno |
| alts:MOM12_1:1w:long | 291 | -0.2751 | -0.3728 | -0.315 | -1.36 | 0.17383 | -0.78 | -1.19 | -1.3003 | -0.5451 | 4 | 0.0049 | 0.0 | ne | odbaceno |
| alts:MOM12_1:1w:short | 291 | -0.2707 | 0.0408 | -0.304 | -1.36 | 0.17383 | -1.88 | 0.17 | -0.1664 | -0.5407 | 4 | -3.2653 | -1.43 | ne | odbaceno |
| alts:HIGH_BRK:14d:long | 79 | -3.703 | -3.1998 | -4.5556 | -1.36 | 0.17383 | -0.45 | -1.43 | -10.9701 | -3.973 | 1 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:10d:short | 20 | -1.6272 | -1.5145 | -2.2475 | -1.39 | None | -1.2 | -0.65 | -0.4797 | -1.8972 | 0 | None | None | ne | premalo |
| alts:HIGH52:4w:long | 72 | -1.364 | -0.2601 | -1.6278 | -1.41 | 0.15854 | -1.03 | -0.96 | -3.4186 | -1.634 | 1 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:20d:long | 16 | -2.3455 | -2.9569 | -3.5223 | -1.42 | None | -0.57 | -2.2 | -5.6655 | -2.6155 | 0 | None | None | ne | premalo |
| commodities:REV5:4w:long | 77 | -0.7819 | -1.2098 | -0.9434 | -1.44 | 0.14987 | -1.11 | -0.91 | 0.3453 | -1.0519 | 0 | None | None | ne | odbaceno |
| stocks:HIGH52:2w:short | 129 | -0.6552 | -0.1885 | -0.728 | -1.46 | 0.14429 | -1.89 | -0.09 | 1.5526 | -0.9252 | - | - | - | ne | odbaceno |
| commodities:REV5:2w:short | 155 | -0.419 | -0.2015 | -0.5073 | -1.46 | 0.14429 | -1.67 | -0.38 | -0.9351 | -0.689 | 0 | None | None | ne | odbaceno |
| commodities:BRK20:2w:short | 153 | -0.4574 | -0.2527 | -0.5202 | -1.46 | 0.14429 | -0.51 | -1.49 | -1.2189 | -0.7274 | 0 | None | None | ne | odbaceno |
| commodities:VOLUP:2w:short | 153 | -0.4454 | -0.4149 | -0.511 | -1.48 | 0.13887 | 0.62 | -2.46 | -0.6515 | -0.7154 | 0 | None | None | ne | odbaceno |
| stocks:REV5:2w:short | 155 | -0.6132 | -0.471 | -0.6927 | -1.53 | 0.12602 | -1.05 | -1.13 | 0.7291 | -0.8832 | - | - | - | ne | odbaceno |
| commodities:SPIKE_DN:5d:short | 62 | -0.8309 | -1.0462 | -1.0484 | -1.54 | 0.12356 | -0.82 | -1.3 | -0.4928 | -1.1009 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:14d:long | 110 | -2.6713 | -2.8595 | -3.1454 | -1.59 | 0.11183 | -0.21 | -2.32 | -3.9959 | -2.9413 | 55 | -1.1351 | -0.56 | ne | odbaceno |
| stocks:HIGH52:1w:long | 260 | -0.2715 | -0.1311 | -0.3017 | -1.66 | 0.09691 | -2.67 | 0.23 | -0.2677 | -0.5415 | - | - | - | ne | odbaceno |
| stocks:REV5:1w:short | 311 | -0.2822 | -0.1352 | -0.3099 | -1.66 | 0.09691 | -1.63 | -0.74 | 0.3552 | -0.5522 | - | - | - | ne | odbaceno |
| alts:HIGH52:4w:short | 72 | -1.7803 | -0.0809 | -2.0286 | -1.68 | 0.09296 | -0.72 | -1.8 | -4.5285 | -2.0503 | 1 | None | None | ne | odbaceno |
| alts:BRK20:2w:long | 161 | -0.8583 | -1.3443 | -1.1253 | -1.7 | 0.08913 | -0.57 | -2.5 | -0.2135 | -1.1283 | 2 | None | None | ne | odbaceno |
| alts:ATTN:1w:short | 319 | -0.3559 | -0.1131 | -0.4428 | -1.71 | 0.08727 | -1.4 | -1.0 | -0.466 | -0.6259 | 4 | 1.0083 | 0.38 | ne | odbaceno |
| stocks:HIGH52:1w:short | 260 | -0.381 | -0.2652 | -0.418 | -1.73 | 0.08363 | -2.04 | -0.26 | 0.3549 | -0.651 | - | - | - | ne | odbaceno |
| stocks:LOWVOL:4w:short | 74 | -2.4901 | -0.5319 | -2.7831 | -1.76 | 0.07841 | -0.37 | -1.96 | 2.7533 | -2.7601 | - | - | - | ne | odbaceno |
| crypto:HIGH_BRK:7d:long | 110 | -3.4102 | -3.3076 | -4.023 | -1.76 | 0.07841 | -2.26 | -0.16 | -12.2591 | -3.6802 | 65 | 3.6623 | 2.04 | ne | odbaceno |
| commodities:VOLUP:4w:long | 76 | -0.947 | -0.1131 | -1.095 | -1.77 | 0.07673 | -0.97 | -1.51 | -2.7653 | -1.217 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:1w:long | 291 | -0.4945 | -0.8852 | -0.5466 | -1.78 | 0.07508 | -0.81 | -1.86 | -1.4398 | -0.7645 | 262 | -0.2513 | -0.78 | ne | odbaceno |
| stocks:SPIKE_UP:5d:short | 202 | -1.3867 | -0.6777 | -1.5226 | -1.79 | 0.07345 | -1.5 | -1.01 | 0.0729 | -1.6567 | - | - | - | ne | odbaceno |
| stocks:SPIKE_DN:5d:long | 179 | -1.0157 | -1.8267 | -1.1981 | -1.81 | 0.0703 | -1.2 | -1.42 | -0.1329 | -1.2857 | - | - | - | ne | odbaceno |
| commodities:HIGH52:2w:long | 129 | -0.4933 | -0.7346 | -0.5844 | -1.84 | 0.06577 | -1.17 | -1.42 | -1.5756 | -0.7633 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:4w:short | 76 | -1.6398 | -0.4517 | -1.8632 | -1.86 | 0.06289 | -1.21 | -1.4 | -0.6127 | -1.9098 | - | - | - | ne | odbaceno |
| commodities:MOM12_1:4w:short | 64 | -1.1683 | -0.5946 | -1.3258 | -1.89 | 0.05876 | -2.17 | -0.4 | -0.999 | -1.4383 | 0 | None | None | ne | odbaceno |
| commodities:ATTN:1w:short | 299 | -0.2345 | -0.233 | -0.2554 | -1.9 | 0.05743 | -1.39 | -1.3 | -0.1052 | -0.5045 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:1w:short | 300 | -0.5102 | 0.0377 | -0.5511 | -1.93 | 0.05361 | -1.07 | -1.63 | 0.1149 | -0.7802 | - | - | - | ne | odbaceno |
| stocks:LOWVOL:4w:long | 74 | -1.5594 | -1.6932 | -1.7765 | -1.99 | 0.04659 | -0.78 | -2.0 | 0.7131 | -1.8294 | - | - | - | ne | odbaceno |
| commodities:BRK20:4w:long | 76 | -0.9637 | -0.3047 | -1.0667 | -1.99 | 0.04659 | -1.35 | -1.45 | -2.3892 | -1.2337 | 0 | None | None | ne | odbaceno |
| commodities:LOWVOL:1w:short | 299 | -0.3696 | -0.0658 | -0.3992 | -1.99 | 0.04659 | -1.45 | -1.36 | -0.2355 | -0.6396 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:2w:short | 149 | -1.1161 | -0.4251 | -1.2362 | -2.0 | 0.0455 | -0.74 | -2.01 | 0.592 | -1.3861 | - | - | - | ne | odbaceno |
| alts:HIGH52:2w:short | 145 | -0.9716 | -0.5225 | -1.0961 | -2.05 | 0.04036 | -1.3 | -1.62 | -3.0697 | -1.2416 | 2 | None | None | ne | odbaceno |
| commodities:REV5:1w:short | 310 | -0.3144 | -0.1282 | -0.3429 | -2.1 | 0.03573 | -1.64 | -1.31 | -0.4733 | -0.5844 | 0 | None | None | ne | odbaceno |
| crypto:VOLUP:4w:long | 80 | -2.5256 | -1.4585 | -3.089 | -2.11 | 0.03486 | -1.95 | -0.84 | -3.4618 | -2.7956 | 75 | -3.2381 | -1.53 | ne | odbaceno |
| commodities:VOLUP:4w:short | 76 | -1.2752 | -1.3258 | -1.431 | -2.11 | 0.03486 | -1.55 | -1.41 | -2.9109 | -1.5452 | 0 | None | None | ne | odbaceno |
| crypto:ATTN:1w:long | 319 | -0.8657 | -1.1828 | -0.989 | -2.15 | 0.03156 | -1.47 | -1.81 | -1.9097 | -1.1357 | 304 | 0.0576 | 0.15 | ne | odbaceno |
| alts:ATTN:4w:long | 79 | -2.2467 | -3.032 | -2.7406 | -2.15 | 0.03156 | -0.51 | -3.1 | -4.2207 | -2.5167 | 1 | None | None | ne | odbaceno |
| stocks:LOWVOL:2w:long | 149 | -0.738 | -1.093 | -0.8219 | -2.22 | 0.02642 | -1.28 | -1.84 | -0.249 | -1.008 | - | - | - | ne | odbaceno |
| alts:SPIKE_UP:14d:long | 159 | -3.0285 | -6.9715 | -3.5625 | -2.25 | 0.02445 | -2.41 | -0.68 | -6.8072 | -3.2985 | 2 | None | None | da | odbaceno |
| commodities:MOM12_1:1w:long | 259 | -0.3632 | -0.3994 | -0.3935 | -2.26 | 0.02382 | -1.33 | -1.95 | -0.6998 | -0.6332 | 0 | None | None | da | odbaceno |
| commodities:REV5:1w:long | 310 | -0.3384 | -0.4492 | -0.3911 | -2.28 | 0.02261 | -1.54 | -1.69 | -1.0947 | -0.6084 | 0 | None | None | da | odbaceno |
| crypto:REV5:4w:long | 80 | -2.8881 | -2.2545 | -3.2871 | -2.39 | 0.01685 | -0.85 | -3.17 | -3.8593 | -3.1581 | 75 | 1.7382 | 1.13 | da | odbaceno |
| alts:HIGH52:2w:long | 145 | -1.1656 | -0.7907 | -1.2754 | -2.43 | 0.0151 | -2.0 | -1.39 | -1.935 | -1.4356 | 2 | None | None | da | odbaceno |
| crypto:VOLUP:1w:long | 323 | -0.8751 | -1.0497 | -1.0247 | -2.45 | 0.01429 | -1.22 | -2.79 | -1.4823 | -1.1451 | 306 | -0.5126 | -1.45 | da | odbaceno |
| commodities:VOLUP:2w:long | 153 | -0.6594 | -0.8734 | -0.7328 | -2.47 | 0.01351 | -1.51 | -2.01 | -0.5267 | -0.9294 | 0 | None | None | da | odbaceno |
| commodities:ATTN:1w:long | 299 | -0.2753 | -0.2082 | -0.2907 | -2.5 | 0.01242 | -2.01 | -1.49 | 0.0747 | -0.5453 | 0 | None | None | da | odbaceno |
| alts:HIGH52:1w:short | 291 | -0.5228 | -0.259 | -0.5576 | -2.54 | 0.01109 | -2.68 | -0.95 | -0.625 | -0.7928 | 4 | -8.0629 | -1.18 | da | odbaceno |
| commodities:BRK20:2w:long | 153 | -0.6325 | -0.6863 | -0.6921 | -2.54 | 0.01109 | -1.02 | -2.64 | -0.5972 | -0.9025 | 0 | None | None | da | odbaceno |
| alts:VOLUP:1w:short | 323 | -0.5173 | -0.2094 | -0.5685 | -2.55 | 0.01077 | -2.37 | -1.06 | -0.0442 | -0.7873 | 5 | -2.7388 | -1.46 | da | odbaceno |
| stocks:LOWVOL:1w:long | 300 | -0.4363 | -0.359 | -0.468 | -2.59 | 0.0096 | -1.79 | -1.86 | -0.3188 | -0.7063 | - | - | - | da | odbaceno |
| alts:REV5:1w:long | 323 | -0.5685 | -1.0596 | -0.6757 | -2.65 | 0.00805 | -0.94 | -3.5 | -0.7458 | -0.8385 | 5 | -1.1811 | -0.3 | da | odbaceno |
| commodities:LOWVOL:1w:long | 299 | -0.2734 | -0.269 | -0.2924 | -2.65 | 0.00805 | -2.12 | -1.59 | -0.132 | -0.5434 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_UP:7d:long | 221 | -2.6565 | -3.6981 | -3.0374 | -2.66 | 0.00781 | -0.43 | -4.5 | -6.4564 | -2.9265 | 121 | -2.5577 | -2.46 | da | odbaceno |
| commodities:MOM12_1:2w:short | 129 | -0.7492 | -0.6331 | -0.8172 | -2.69 | 0.00715 | -2.92 | -0.84 | -0.6661 | -1.0192 | 0 | None | None | da | odbaceno |
| alts:BRK20:1w:long | 323 | -0.5998 | -0.8342 | -0.6684 | -2.7 | 0.00693 | -1.67 | -2.38 | -0.705 | -0.8698 | 5 | -5.2001 | -1.38 | da | odbaceno |
| crypto:ATTN:4w:long | 79 | -3.1751 | -3.01 | -3.5353 | -2.71 | 0.00673 | -2.42 | -1.3 | -9.4896 | -3.4451 | 74 | 2.0829 | 1.13 | da | odbaceno |
| stocks:VOLUP:1w:short | 308 | -0.4307 | -0.3138 | -0.4593 | -2.81 | 0.00495 | -2.52 | -1.4 | -0.4432 | -0.7007 | - | - | - | da | odbaceno |
| crypto:SPIKE_DN:7d:long | 130 | -5.6274 | -7.0293 | -6.624 | -2.81 | 0.00495 | -1.1 | -2.86 | -10.5387 | -5.8974 | 44 | 2.1248 | 0.58 | da | odbaceno |
| alts:SPIKE_DN:7d:long | 274 | -3.6221 | -6.9886 | -4.4233 | -2.84 | 0.00451 | -1.13 | -3.9 | -6.7342 | -3.8921 | 0 | None | None | da | odbaceno |
| commodities:SPIKE_UP:5d:long | 67 | -1.4319 | -1.7735 | -1.7133 | -2.87 | 0.0041 | -2.16 | -1.87 | -0.6355 | -1.7019 | 0 | None | None | da | odbaceno |
| alts:HIGH52:1w:long | 291 | -0.7386 | -0.8213 | -0.8372 | -2.93 | 0.00339 | -2.51 | -1.58 | -1.2374 | -1.0086 | 4 | -1.5359 | -0.58 | da | odbaceno |
| alts:VOLUP:2w:long | 161 | -1.4276 | -1.5349 | -1.6057 | -2.96 | 0.00308 | -1.64 | -3.3 | -1.9208 | -1.6976 | 2 | None | None | da | odbaceno |
| commodities:BRK20:1w:short | 307 | -0.4325 | -0.3472 | -0.4636 | -2.97 | 0.00298 | -2.69 | -1.51 | -0.1616 | -0.7025 | 0 | None | None | da | odbaceno |
| stocks:SPIKE_UP:10d:short | 96 | -5.4418 | -1.979 | -5.6846 | -3.02 | 0.00253 | -2.3 | -1.92 | 1.3064 | -5.7118 | - | - | - | da | odbaceno |
| commodities:VOLUP:1w:long | 307 | -0.407 | -0.3586 | -0.4374 | -3.12 | 0.00181 | -3.0 | -1.23 | 0.0022 | -0.677 | 0 | None | None | da | odbaceno |
| commodities:BRK20:1w:long | 307 | -0.4308 | -0.4102 | -0.4607 | -3.26 | 0.00111 | -2.77 | -1.85 | -0.013 | -0.7008 | 0 | None | None | da | odbaceno |
| commodities:VOLUP:1w:short | 307 | -0.4319 | -0.4259 | -0.4587 | -3.29 | 0.001 | -2.65 | -1.95 | -0.3914 | -0.7019 | 0 | None | None | da | odbaceno |
| commodities:HIGH52:1w:long | 259 | -0.4337 | -0.3065 | -0.456 | -3.42 | 0.00063 | -2.59 | -2.23 | -0.7557 | -0.7037 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_DN:28d:long | 36 | -18.4836 | -20.2762 | -21.8078 | -3.45 | 0.00056 | -1.74 | -4.33 | -24.691 | -18.7536 | 11 | -5.4473 | -1.63 | da | odbaceno |
| commodities:MOM12_1:1w:short | 259 | -0.5241 | -0.4284 | -0.5566 | -3.63 | 0.00028 | -3.2 | -1.81 | -0.7743 | -0.7941 | 0 | None | None | da | odbaceno |
| commodities:HIGH52:2w:short | 129 | -1.1865 | -0.8532 | -1.2656 | -3.65 | 0.00026 | -3.22 | -1.92 | -1.2577 | -1.4565 | 0 | None | None | da | odbaceno |
| alts:ATTN:1w:long | 319 | -1.0206 | -1.1065 | -1.1544 | -3.84 | 0.00012 | -2.03 | -3.91 | -2.2294 | -1.2906 | 4 | -4.6096 | -1.78 | da | odbaceno |
| alts:ATTN:2w:long | 159 | -1.606 | -1.7247 | -1.7069 | -3.89 | 0.0001 | -1.45 | -4.33 | -4.4686 | -1.876 | 2 | None | None | da | odbaceno |
| crypto:SPIKE_DN:14d:long | 70 | -10.8763 | -12.718 | -11.7599 | -4.08 | 5e-05 | -1.74 | -5.0 | -19.5283 | -11.1463 | 26 | -3.6615 | -1.05 | da | odbaceno |
| commodities:HIGH52:1w:short | 259 | -0.6474 | -0.6637 | -0.6719 | -4.34 | 1e-05 | -3.43 | -2.68 | -0.8195 | -0.9174 | 0 | None | None | da | odbaceno |
| crypto:REV5:2w:long | 161 | -2.2278 | -2.6325 | -2.3771 | -4.46 | 1e-05 | -2.62 | -4.37 | -3.7558 | -2.4978 | 152 | -0.6417 | -1.06 | da | odbaceno |
| alts:SPIKE_UP:7d:long | 320 | -2.9101 | -4.5566 | -3.0654 | -4.74 | 0.0 | -3.61 | -3.06 | -8.0973 | -3.1801 | 2 | None | None | da | odbaceno |
| alts:VOLUP:1w:long | 323 | -1.1291 | -1.2165 | -1.1865 | -5.2 | 0.0 | -3.4 | -4.24 | -1.7012 | -1.3991 | 5 | -4.4315 | -2.05 | da | odbaceno |
| crypto:REV5:1w:long | 323 | -1.4914 | -1.5369 | -1.5671 | -5.81 | 0.0 | -4.27 | -4.12 | -2.5657 | -1.7614 | 306 | -0.8835 | -2.84 | da | odbaceno |
| alts:SPIKE_UP:3d:long | 322 | -2.8065 | -3.6837 | -2.9669 | -5.82 | 0.0 | -6.37 | -2.14 | -6.0043 | -3.0765 | 2 | None | None | da | odbaceno |

## Opisni slucaj: GME (vlasnikov ulaz 2026-10-03)

Gde je GME po svakoj rang-porodici na poslednjoj sveci pre ulaza (2026-10-02). Percentil 1.0 = najvise u univerzumu (od 71 clanova).

| porodica | ocena | percentil |
|---|---|---|
| MOM12_1 | -0.3149 | 0.086 |
| HIGH52 | 0.9074 | 0.686 |
| REV5 | -0.056 | 0.129 |
| VOLUP | 0.0326 | 0.829 |
| BRK20 | -0.0128 | 0.657 |
| LOWVOL | -0.0261 | 0.686 |
| ATTN | 1.4911 | 0.957 |

Dogadjaji u poslednjih 10 svecâ: nijedan.

# Lovac: studija na sirem univerzumu (2026-12-13)

Univerzumi: stocks 67 instrumenata (2020-12-14 do 2026-12-11); crypto 417 instrumenata (2020-08-27 do 2026-12-12); alts 572 instrumenata (2020-08-27 do 2026-12-12); commodities 20 instrumenata (2020-12-14 do 2026-12-11).
Testova: 240 (rang-porodice x horizonti x noge, dogadjaji x horizonti x noge), FDR 10% preko svih. Trosak 0.23% po krugu (strogo 0.50%). Mera = prosecan neto prinos ODABRANE grupe minus prosek univerzuma; nepreklapajuci periodi; t preko perioda.
Status: kandidat 4, nagovestaj 13, odbaceno 213, premalo 10.

Izvedivost: kolone 'izvedivo' su isti test samo na simbolima koje Liquid ima SADA (pristrasno prema preziveloj listi); kandidat mora da bude pozitivan i tamo (t >= 1).

Ogranicenja (cita se pre brojeva): nema stopova u testu; ulaz je otvaranje sledece svece, a uzivo se ulazi sat-dva kasnije. Zato jedino 'potvrdjen' (posle prolaska unapred) ima ikakvu tezinu.
- stocks: spisak je prema SADASNJOJ listi Liquid-a (preziveli i popularni), pa su istorijski rezultati verovatno prelepi.
- crypto: clanstvo je point-in-time (prvih 40 po prometu na dan, ukljucuje i kasnije ugasene kovanice), ali se trguje samo kovanicama koje Liquid sada ima; podaci su Binance spot, ne Liquid; uzivo se ulazi sat-dva posle otvaranja dnevne svece (dodato 0.10% troska).
- alts: tanje knjige i veci skokovi nego kod velikih kovanica (dodato 0.20% troska); mnoge kovanice nemaju HL trziste, pa se trguje samo delom studiranog skupa; skokovi su cesto vesti (listing, partnerstvo) koje podaci cene i obima ne mogu da predvide, pa je pitanje samo da li se posle prvog skoka isplati pratiti ili obrnuto; podaci su Binance spot, ne Liquid.
- commodities: Yahoo futures serije NISU ispravljene za zamenu ugovora (skokovi pri roll-u), pa je rezultat zasumljen i dodato je 0.15% troska; platinum, paladijum i aluminijum nisu u studiji (Yahoo nema obim).

## Svi testovi, poredjani po t

| pravilo | n | neto % | medijana % | bez najboljeg % | t | p | t prvi deo | t zadnji deo | zadnjih 270 d % | strogi trosak % | izvedivo n | izvedivo neto % | izvedivo t | FDR | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crypto:BRK20:2w:short | 161 | 3.2036 | 3.4346 | 3.0614 | 6.09 | 0.0 | 3.47 | 5.54 | 6.2046 | 2.9336 | 161 | 0.4161 | 0.48 | da | nagovestaj |
| crypto:BRK20:1w:short | 323 | 1.5304 | 1.6532 | 1.4541 | 5.34 | 0.0 | 3.46 | 4.46 | 2.6753 | 1.2604 | 323 | 0.2955 | 0.79 | da | nagovestaj |
| crypto:LOWVOL:2w:short | 158 | 3.5329 | 3.435 | 3.3367 | 4.87 | 0.0 | 2.51 | 4.93 | 10.0145 | 3.2629 | 158 | -0.0535 | -0.05 | da | nagovestaj |
| crypto:BRK20:4w:short | 80 | 5.1263 | 4.3084 | 4.6721 | 4.43 | 1e-05 | 2.05 | 4.97 | 8.7846 | 4.8563 | 80 | 1.526 | 1.13 | da | kandidat |
| alts:SPIKE_UP:3d:short | 323 | 1.9353 | 2.8208 | 1.8271 | 4.03 | 6e-05 | 4.89 | 1.04 | 4.3996 | 1.6653 | 10 | 0.4122 | 0.13 | da | kandidat |
| crypto:SPIKE_DN:14d:short | 70 | 10.2163 | 12.058 | 9.2638 | 3.84 | 0.00012 | 1.56 | 4.81 | 18.8683 | 9.9463 | 30 | 5.0187 | 1.5 | da | kandidat |
| crypto:LOWVOL:1w:short | 318 | 1.4051 | 1.6011 | 1.3367 | 3.58 | 0.00034 | 1.53 | 4.63 | 4.3773 | 1.1351 | 318 | -0.1188 | -0.25 | da | nagovestaj |
| alts:SPIKE_UP:7d:short | 321 | 2.061 | 3.695 | 1.9318 | 3.36 | 0.00078 | 2.63 | 2.1 | 6.8449 | 1.791 | 10 | -0.2068 | -0.04 | da | kandidat |
| crypto:SPIKE_DN:28d:short | 36 | 17.8236 | 19.6162 | 16.3448 | 3.33 | 0.00087 | 1.66 | 4.21 | 24.031 | 17.5536 | 12 | 5.0583 | 1.26 | da | nagovestaj |
| crypto:BRK20:2w:long | 161 | 1.7471 | 1.2847 | 1.5201 | 3.09 | 0.002 | 2.72 | 1.46 | 0.8295 | 1.4771 | 161 | 0.0603 | 0.07 | da | nagovestaj |
| crypto:LOWVOL:4w:short | 79 | 4.3982 | 4.7955 | 3.9258 | 3.01 | 0.00261 | 1.07 | 4.37 | 13.252 | 4.1282 | 79 | -1.6315 | -0.68 | da | nagovestaj |
| stocks:SPIKE_UP:10d:long | 96 | 6.0424 | 1.8461 | 4.8577 | 2.98 | 0.00288 | 2.23 | 1.99 | -2.0209 | 5.7724 | - | - | - | da | nagovestaj |
| alts:LOWVOL:4w:long | 79 | 2.1623 | 1.0111 | 1.7851 | 2.98 | 0.00288 | 2.6 | 1.58 | -0.4649 | 1.8923 | 4 | -4.2293 | -0.69 | da | nagovestaj |
| crypto:LOWVOL:2w:long | 158 | 1.2455 | 1.628 | 1.1342 | 2.74 | 0.00614 | 0.69 | 4.3 | 2.7405 | 0.9755 | 158 | -0.4067 | -0.57 | da | nagovestaj |
| crypto:SPIKE_DN:7d:short | 130 | 4.9674 | 6.3693 | 4.452 | 2.48 | 0.01314 | 0.82 | 2.68 | 9.8787 | 4.6974 | 53 | -0.7659 | -0.23 | da | nagovestaj |
| crypto:LOWVOL:4w:long | 79 | 2.8832 | 4.1021 | 2.5695 | 2.37 | 0.01779 | 0.55 | 4.39 | 3.6244 | 2.6132 | 79 | 0.739 | 0.35 | da | nagovestaj |
| alts:SPIKE_DN:7d:short | 273 | 2.7045 | 6.1148 | 2.4247 | 2.11 | 0.03486 | 0.75 | 3.03 | 6.3362 | 2.4345 | 2 | None | None | ne | nagovestaj |
| crypto:SPIKE_UP:7d:short | 221 | 1.9376 | 2.9781 | 1.7503 | 1.94 | 0.05238 | -0.01 | 3.77 | 5.573 | 1.6676 | 137 | -0.3006 | -0.19 | ne | odbaceno |
| alts:LOWVOL:4w:short | 79 | 1.8557 | 1.7186 | 1.6125 | 1.9 | 0.05743 | 0.22 | 3.52 | 4.4203 | 1.5857 | 4 | -4.1437 | -0.38 | ne | odbaceno |
| crypto:LOWVOL:1w:long | 318 | 0.5124 | 0.5828 | 0.4307 | 1.89 | 0.05876 | 0.69 | 2.33 | 0.9656 | 0.2424 | 318 | -0.3641 | -1.08 | ne | odbaceno |
| commodities:HIGH_BRK:20d:long | 12 | 5.1793 | 1.824 | 2.8673 | 1.7 | None | 1.55 | 0.94 | 1.4103 | 4.9093 | 0 | None | None | ne | premalo |
| alts:SPIKE_UP:14d:short | 160 | 2.262 | 6.2136 | 2.0451 | 1.69 | 0.09103 | 2.0 | 0.3 | 5.2671 | 1.992 | 6 | 4.0972 | 0.68 | ne | odbaceno |
| commodities:HIGH_BRK:10d:long | 23 | 2.077 | 1.2638 | 1.2919 | 1.54 | None | 1.57 | 0.34 | -2.4919 | 1.807 | 0 | None | None | ne | premalo |
| stocks:MOM12_1:4w:long | 64 | 1.5713 | 0.789 | 1.1495 | 1.53 | 0.12602 | 0.8 | 1.31 | 0.892 | 1.3013 | - | - | - | ne | odbaceno |
| stocks:VOLUP:4w:long | 76 | 1.1217 | -0.1785 | 0.6769 | 1.5 | 0.13361 | 1.59 | 0.69 | -1.434 | 0.8517 | - | - | - | ne | odbaceno |
| crypto:HIGH52:2w:short | 145 | 0.8415 | 0.6992 | 0.6778 | 1.5 | 0.13361 | 0.85 | 1.33 | 1.6943 | 0.5715 | 143 | 0.5789 | 0.91 | ne | odbaceno |
| crypto:VOLUP:4w:short | 80 | 1.5222 | 1.0824 | 1.1872 | 1.49 | 0.13622 | 0.96 | 1.39 | 1.0121 | 1.2522 | 80 | -2.5598 | -1.31 | ne | odbaceno |
| alts:LOWVOL:2w:long | 158 | 0.6247 | 0.4301 | 0.3615 | 1.42 | 0.15561 | 0.67 | 1.89 | 0.6104 | 0.3547 | 7 | 1.0697 | 0.37 | ne | odbaceno |
| crypto:MOM12_1:2w:short | 145 | 0.7795 | 1.2938 | 0.6073 | 1.4 | 0.16151 | 0.4 | 1.83 | 0.5096 | 0.5095 | 143 | 0.1209 | 0.19 | ne | odbaceno |
| commodities:SPIKE_UP:5d:short | 73 | 0.6809 | 1.2774 | 0.5566 | 1.38 | 0.16759 | 0.61 | 1.48 | 1.3514 | 0.4109 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:7d:short | 111 | 2.6305 | 2.0208 | 2.0236 | 1.36 | 0.17383 | 1.9 | -0.05 | 10.2705 | 2.3605 | 67 | -3.7784 | -2.16 | ne | odbaceno |
| alts:LOWVOL:2w:short | 158 | 0.7146 | 1.108 | 0.59 | 1.31 | 0.1902 | -0.39 | 3.11 | 1.7559 | 0.4446 | 7 | -1.1326 | -0.27 | ne | odbaceno |
| crypto:MOM12_1:4w:short | 72 | 1.5142 | 3.1999 | 1.2447 | 1.3 | 0.1936 | 0.21 | 2.52 | 2.6714 | 1.2442 | 71 | 0.8671 | 0.67 | ne | odbaceno |
| stocks:MOM12_1:2w:long | 130 | 0.5889 | 0.1786 | 0.4475 | 1.26 | 0.20767 | 0.82 | 0.95 | 0.1501 | 0.3189 | - | - | - | ne | odbaceno |
| stocks:VOLUP:2w:long | 154 | 0.4051 | 0.2951 | 0.2828 | 1.23 | 0.2187 | 0.97 | 0.78 | 0.9852 | 0.1351 | - | - | - | ne | odbaceno |
| crypto:SPIKE_UP:14d:short | 110 | 2.0113 | 2.1995 | 1.5008 | 1.2 | 0.23014 | -0.1 | 2.06 | 3.7596 | 1.7413 | 65 | -3.2347 | -1.42 | ne | odbaceno |
| crypto:BRK20:1w:long | 323 | 0.4327 | 0.382 | 0.2913 | 1.17 | 0.242 | 0.97 | 0.65 | -0.4886 | 0.1627 | 323 | 0.1108 | 0.25 | ne | odbaceno |
| crypto:HIGH52:2w:long | 145 | 0.6371 | 0.4797 | 0.4315 | 1.1 | 0.27133 | 1.16 | 0.25 | -0.9717 | 0.3671 | 143 | 0.0093 | 0.01 | ne | odbaceno |
| crypto:ATTN:2w:short | 159 | 0.5424 | 0.0704 | 0.4053 | 1.08 | 0.28014 | 0.23 | 2.06 | 0.2251 | 0.2724 | 159 | 0.2894 | 0.37 | ne | odbaceno |
| alts:HIGH_BRK:14d:short | 80 | 2.8683 | 3.1704 | 2.116 | 1.07 | 0.28462 | 0.2 | 1.26 | 8.5425 | 2.5983 | 0 | None | None | ne | odbaceno |
| crypto:VOLUP:2w:short | 161 | 0.5727 | 0.9674 | 0.3984 | 1.06 | 0.28914 | 0.94 | 0.5 | 2.5527 | 0.3027 | 161 | -0.6788 | -0.86 | ne | odbaceno |
| crypto:HIGH52:4w:short | 72 | 1.2653 | 2.3369 | 0.9543 | 1.02 | 0.30773 | 0.12 | 1.92 | 3.3076 | 0.9953 | 71 | 1.2714 | 1.03 | ne | odbaceno |
| stocks:SPIKE_DN:5d:short | 175 | 0.5384 | 1.2703 | 0.3144 | 0.95 | 0.34211 | 0.72 | 0.61 | -0.4641 | 0.2684 | - | - | - | ne | odbaceno |
| alts:BRK20:4w:short | 80 | 0.9122 | 0.0093 | 0.3682 | 0.9 | 0.36812 | 0.46 | 1.29 | -0.2246 | 0.6422 | 4 | 0.6057 | 0.06 | ne | odbaceno |
| stocks:SPIKE_UP:5d:long | 202 | 0.6143 | 0.0525 | 0.332 | 0.87 | 0.3843 | 0.5 | 0.72 | -0.4804 | 0.3443 | - | - | - | ne | odbaceno |
| crypto:BRK20:4w:long | 80 | 1.0375 | 2.5224 | 0.6442 | 0.84 | 0.40091 | -0.06 | 1.78 | -1.2721 | 0.7675 | 80 | -1.2892 | -0.77 | ne | odbaceno |
| stocks:SPIKE_DN:20d:short | 42 | 1.728 | 3.2966 | 1.1478 | 0.82 | 0.41222 | 0.98 | 0.14 | 3.122 | 1.458 | - | - | - | ne | odbaceno |
| alts:LOWVOL:1w:short | 318 | 0.2108 | 0.3401 | 0.1674 | 0.8 | 0.42371 | -1.6 | 3.6 | 1.4671 | -0.0592 | 18 | 1.4067 | 1.12 | ne | odbaceno |
| stocks:SPIKE_UP:20d:long | 49 | 2.2163 | 0.2541 | 0.6915 | 0.77 | 0.4413 | 1.23 | -0.28 | -11.0728 | 1.9463 | - | - | - | ne | odbaceno |
| alts:ATTN:4w:short | 79 | 0.716 | 0.8724 | 0.2726 | 0.76 | 0.44725 | 0.51 | 0.85 | 2.5574 | 0.446 | 4 | 11.6623 | 4.14 | ne | odbaceno |
| crypto:REV5:4w:short | 80 | 1.1214 | 1.6261 | 0.6891 | 0.73 | 0.46539 | 1.12 | -0.48 | 7.0589 | 0.8514 | 80 | -2.405 | -0.95 | ne | odbaceno |
| crypto:HIGH_BRK:14d:short | 60 | 2.3825 | 2.9246 | 1.1123 | 0.69 | 0.49019 | 0.57 | 0.39 | 9.6958 | 2.1125 | 34 | -4.8161 | -1.69 | ne | odbaceno |
| crypto:ATTN:1w:short | 319 | 0.1941 | 0.2946 | 0.1337 | 0.68 | 0.4965 | -0.48 | 2.39 | 0.2814 | -0.0759 | 319 | -0.4657 | -0.98 | ne | odbaceno |
| commodities:ATTN:4w:short | 74 | 0.3812 | -0.2451 | 0.1276 | 0.67 | 0.50286 | -0.15 | 1.0 | 3.3766 | 0.1112 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:20d:short | 33 | 1.2545 | 0.6311 | 0.0288 | 0.58 | 0.56191 | 0.51 | 0.25 | -2.6052 | 0.9845 | - | - | - | ne | odbaceno |
| alts:SPIKE_DN:14d:short | 134 | 1.6486 | 6.5421 | 1.3344 | 0.57 | 0.56868 | 2.19 | -0.3 | 9.7001 | 1.3786 | 1 | None | None | ne | odbaceno |
| commodities:SPIKE_UP:10d:short | 37 | 0.6216 | 1.7076 | 0.319 | 0.56 | 0.57548 | 0.51 | 0.33 | 2.5072 | 0.3516 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:28d:short | 53 | 2.0128 | 5.9057 | 0.2381 | 0.52 | 0.60306 | -1.3 | 2.44 | 11.3168 | 1.7428 | 23 | -3.8375 | -0.89 | ne | odbaceno |
| crypto:MOM12_1:1w:short | 291 | 0.1335 | 0.2527 | 0.0841 | 0.51 | 0.61005 | 0.23 | 0.52 | -0.5583 | -0.1365 | 287 | -0.1274 | -0.44 | ne | odbaceno |
| stocks:HIGH_BRK:5d:short | 134 | 0.3416 | 0.5928 | 0.0156 | 0.49 | 0.62413 | 0.57 | 0.04 | 1.1122 | 0.0716 | - | - | - | ne | odbaceno |
| alts:VOLUP:4w:short | 80 | 0.2962 | 0.3645 | 0.0723 | 0.42 | 0.67449 | -0.26 | 1.19 | 1.9253 | 0.0262 | 4 | 11.314 | 3.58 | ne | odbaceno |
| alts:BRK20:4w:long | 80 | 0.4613 | -0.2257 | -0.2267 | 0.42 | 0.67449 | 0.86 | -0.74 | -0.0196 | 0.1913 | 4 | 9.3024 | 0.88 | ne | odbaceno |
| stocks:BRK20:4w:long | 76 | 0.246 | 1.0014 | 0.1014 | 0.39 | 0.69654 | 0.4 | 0.17 | -0.6369 | -0.024 | - | - | - | ne | odbaceno |
| alts:ATTN:2w:short | 159 | 0.1615 | -0.025 | -0.0561 | 0.38 | 0.70395 | 0.23 | 0.4 | -0.4745 | -0.1085 | 7 | 2.0249 | 0.59 | ne | odbaceno |
| commodities:SPIKE_DN:20d:short | 16 | 0.7152 | 1.8797 | -0.1204 | 0.38 | None | -0.3 | 1.82 | 5.5908 | 0.4452 | 0 | None | None | ne | premalo |
| stocks:HIGH_BRK:10d:long | 68 | 0.4782 | -0.1215 | -0.0974 | 0.36 | 0.71885 | 0.18 | 0.34 | -1.136 | 0.2082 | - | - | - | ne | odbaceno |
| crypto:HIGH52:4w:long | 72 | 0.4821 | 0.4927 | -0.1205 | 0.36 | 0.71885 | 0.38 | 0.08 | -2.4885 | 0.2121 | 71 | 0.3106 | 0.18 | ne | odbaceno |
| alts:SPIKE_DN:3d:short | 274 | 0.4257 | 3.7059 | 0.2347 | 0.29 | 0.77182 | 0.19 | 0.27 | 1.4248 | 0.1557 | 2 | None | None | ne | odbaceno |
| stocks:MOM12_1:1w:long | 260 | 0.063 | 0.1092 | 0.0084 | 0.27 | 0.78716 | 0.29 | 0.13 | -0.4382 | -0.207 | - | - | - | ne | odbaceno |
| stocks:MOM12_1:4w:short | 64 | 0.1874 | 0.7409 | 0.0291 | 0.26 | 0.79486 | -0.25 | 0.91 | 2.3777 | -0.0826 | - | - | - | ne | odbaceno |
| stocks:REV5:4w:long | 77 | 0.3366 | -0.8325 | -0.9356 | 0.23 | 0.81809 | 0.55 | -0.75 | -0.0855 | 0.0666 | - | - | - | ne | odbaceno |
| crypto:HIGH52:1w:short | 291 | 0.0518 | 0.5963 | -0.0002 | 0.19 | 0.84931 | 0.38 | -0.15 | -0.4963 | -0.2182 | 287 | 0.1684 | 0.53 | ne | odbaceno |
| crypto:HIGH_BRK:28d:short | 27 | 1.5421 | 6.4546 | -0.7636 | 0.19 | None | 0.16 | 0.1 | 16.274 | 1.2721 | 15 | -7.7968 | -1.09 | ne | premalo |
| alts:BRK20:1w:short | 323 | 0.0352 | -0.0601 | -0.0246 | 0.18 | 0.85715 | -0.54 | 1.14 | 0.772 | -0.2348 | 19 | -0.6288 | -0.34 | ne | odbaceno |
| commodities:SPIKE_DN:5d:long | 72 | 0.1014 | 0.0606 | -0.0884 | 0.17 | 0.86501 | -0.03 | 0.27 | -0.7503 | -0.1686 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:2w:long | 150 | 0.0387 | -0.1727 | -0.0395 | 0.15 | 0.88076 | 0.29 | -0.1 | -0.1776 | -0.2313 | - | - | - | ne | odbaceno |
| stocks:SPIKE_DN:10d:short | 84 | 0.276 | 1.0921 | -0.1868 | 0.15 | 0.88076 | -0.68 | 1.5 | 4.6002 | 0.006 | - | - | - | ne | odbaceno |
| commodities:BRK20:4w:short | 76 | 0.0937 | -0.2831 | -0.1145 | 0.15 | 0.88076 | 0.79 | -0.5 | -3.1537 | -0.1763 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:1w:short | 300 | 0.0107 | 0.1751 | -0.0184 | 0.09 | 0.92829 | 0.55 | -0.52 | 0.1601 | -0.2593 | - | - | - | ne | odbaceno |
| crypto:ATTN:4w:short | 79 | 0.089 | 0.8914 | -0.1878 | 0.09 | 0.92829 | -0.71 | 1.78 | 1.2081 | -0.181 | 79 | -0.9082 | -0.51 | ne | odbaceno |
| stocks:BRK20:1w:long | 308 | 0.0124 | 0.0975 | -0.0373 | 0.08 | 0.93624 | 0.25 | -0.13 | 0.0082 | -0.2576 | - | - | - | ne | odbaceno |
| commodities:MOM12_1:4w:long | 64 | 0.0667 | 0.4149 | -0.1421 | 0.08 | 0.93624 | 0.54 | -0.43 | -0.9444 | -0.2033 | 0 | None | None | ne | odbaceno |
| alts:HIGH_BRK:7d:long | 159 | 0.1045 | -2.8785 | -0.8115 | 0.05 | 0.96012 | 0.43 | -0.31 | -0.0148 | -0.1655 | 0 | None | None | ne | odbaceno |
| alts:REV5:1w:short | 323 | 0.0112 | 0.1465 | -0.0502 | 0.04 | 0.96809 | -0.4 | 0.66 | 1.5812 | -0.2588 | 19 | -0.3754 | -0.22 | ne | odbaceno |
| commodities:REV5:2w:long | 155 | 0.0074 | 0.0819 | -0.0766 | 0.03 | 0.97607 | -0.38 | 0.44 | 0.0131 | -0.2626 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:10d:short | 38 | -0.1177 | 0.5893 | -0.8475 | -0.11 | 0.91241 | -1.05 | 0.76 | -0.202 | -0.3877 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:4w:long | 72 | -0.1769 | -1.5434 | -0.6226 | -0.14 | 0.88866 | 0.14 | -0.51 | -1.4655 | -0.4469 | 71 | 0.4556 | 0.3 | ne | odbaceno |
| crypto:VOLUP:1w:short | 323 | -0.0402 | 0.487 | -0.0908 | -0.14 | 0.88866 | 0.07 | -0.31 | 0.5025 | -0.3102 | 323 | -0.6688 | -1.87 | ne | odbaceno |
| commodities:SPIKE_UP:20d:long | 22 | -0.3317 | -2.0889 | -2.3349 | -0.14 | None | -1.85 | 0.76 | 0.4262 | -0.6017 | 0 | None | None | ne | premalo |
| alts:LOWVOL:1w:long | 318 | -0.0306 | 0.1118 | -0.0975 | -0.15 | 0.88076 | -1.68 | 2.5 | 0.4872 | -0.3006 | 18 | 0.2467 | 0.16 | ne | odbaceno |
| stocks:MOM12_1:2w:short | 130 | -0.0621 | -0.2747 | -0.1356 | -0.17 | 0.86501 | -0.57 | 0.5 | 1.0207 | -0.3321 | - | - | - | ne | odbaceno |
| commodities:SPIKE_UP:20d:short | 22 | -0.4283 | 1.3289 | -0.9692 | -0.18 | None | 1.41 | -0.92 | -1.1862 | -0.6983 | 0 | None | None | ne | premalo |
| commodities:HIGH_BRK:5d:short | 48 | -0.1282 | -0.1831 | -0.5078 | -0.18 | 0.85715 | -0.88 | 0.64 | 1.097 | -0.3982 | 0 | None | None | ne | odbaceno |
| crypto:REV5:1w:short | 323 | -0.0715 | 0.4366 | -0.1364 | -0.19 | 0.84931 | -0.8 | 1.4 | 1.5219 | -0.3415 | 323 | -0.9432 | -1.98 | ne | odbaceno |
| alts:HIGH_BRK:3d:short | 159 | -0.2634 | 0.4644 | -0.5409 | -0.2 | 0.84148 | -0.67 | 0.38 | 6.2719 | -0.5334 | 0 | None | None | ne | odbaceno |
| commodities:LOWVOL:4w:short | 74 | -0.1457 | 0.4913 | -0.4062 | -0.2 | 0.84148 | 0.39 | -0.64 | -1.7286 | -0.4157 | 0 | None | None | ne | odbaceno |
| stocks:REV5:4w:short | 77 | -0.1644 | -0.1507 | -0.4241 | -0.21 | 0.83367 | 0.45 | -0.64 | 3.1313 | -0.4344 | - | - | - | ne | odbaceno |
| alts:VOLUP:4w:long | 80 | -0.2478 | -0.07 | -0.8951 | -0.23 | 0.81809 | 0.05 | -0.71 | 0.0117 | -0.5178 | 4 | -5.1801 | -0.96 | ne | odbaceno |
| crypto:HIGH_BRK:28d:long | 27 | -2.2021 | -7.1146 | -7.6674 | -0.27 | None | -0.22 | -0.15 | -16.934 | -2.4721 | 15 | 7.1368 | 1.0 | ne | premalo |
| alts:REV5:2w:short | 161 | -0.1682 | 0.5869 | -0.2889 | -0.32 | 0.74897 | -0.84 | 0.71 | 1.8343 | -0.4382 | 7 | -3.8372 | -2.08 | ne | odbaceno |
| stocks:REV5:1w:long | 311 | -0.0547 | -0.1824 | -0.095 | -0.33 | 0.7414 | 0.29 | -0.75 | 0.0081 | -0.3247 | - | - | - | ne | odbaceno |
| crypto:REV5:2w:short | 161 | -0.2223 | 0.2227 | -0.395 | -0.37 | 0.71138 | -0.67 | 0.42 | 3.5167 | -0.4923 | 161 | -1.2161 | -1.46 | ne | odbaceno |
| stocks:SPIKE_DN:10d:long | 84 | -0.736 | -1.5521 | -1.7735 | -0.41 | 0.68181 | 0.5 | -1.71 | -5.0602 | -1.006 | - | - | - | ne | odbaceno |
| stocks:VOLUP:1w:long | 308 | -0.0766 | -0.2374 | -0.124 | -0.43 | 0.6672 | -0.13 | -0.47 | 0.0059 | -0.3466 | - | - | - | ne | odbaceno |
| alts:HIGH_BRK:3d:long | 159 | -0.5966 | -1.3244 | -0.9589 | -0.45 | 0.65271 | 0.12 | -0.75 | -7.1319 | -0.8666 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:2w:short | 150 | -0.1223 | -0.4172 | -0.1831 | -0.47 | 0.63836 | 0.44 | -1.41 | -0.264 | -0.3923 | - | - | - | ne | odbaceno |
| alts:HIGH_BRK:7d:short | 159 | -0.9645 | 2.0185 | -1.2831 | -0.47 | 0.63836 | -0.81 | 0.09 | -0.8452 | -1.2345 | 0 | None | None | ne | odbaceno |
| stocks:ATTN:1w:long | 300 | -0.0617 | -0.1827 | -0.0951 | -0.48 | 0.63123 | -0.47 | -0.21 | 0.1394 | -0.3317 | - | - | - | ne | odbaceno |
| stocks:VOLUP:4w:short | 76 | -0.3272 | 0.3894 | -0.5238 | -0.49 | 0.62413 | 0.2 | -0.79 | -2.6772 | -0.5972 | - | - | - | ne | odbaceno |
| alts:VOLUP:2w:short | 161 | -0.1945 | -0.0401 | -0.2999 | -0.49 | 0.62413 | 0.06 | -0.94 | 0.5468 | -0.4645 | 7 | 6.0888 | 2.05 | ne | odbaceno |
| commodities:MOM12_1:2w:long | 130 | -0.1947 | 0.2942 | -0.2669 | -0.51 | 0.61005 | 0.34 | -1.18 | -0.8684 | -0.4647 | 0 | None | None | ne | odbaceno |
| stocks:HIGH52:4w:long | 64 | -0.3386 | -0.1468 | -0.5289 | -0.52 | 0.60306 | -1.45 | 0.57 | 2.0963 | -0.6086 | - | - | - | ne | odbaceno |
| commodities:HIGH52:4w:long | 64 | -0.3025 | 0.3541 | -0.5605 | -0.52 | 0.60306 | 0.89 | -1.51 | -4.3627 | -0.5725 | 0 | None | None | ne | odbaceno |
| commodities:ATTN:2w:long | 150 | -0.1315 | 0.0235 | -0.1776 | -0.56 | 0.57548 | -0.9 | 0.16 | 0.8789 | -0.4015 | 0 | None | None | ne | odbaceno |
| alts:BRK20:2w:short | 161 | -0.2392 | -0.1806 | -0.4128 | -0.58 | 0.56191 | -0.9 | 0.47 | 0.0802 | -0.5092 | 7 | 6.3657 | 4.38 | ne | odbaceno |
| commodities:SPIKE_DN:10d:long | 38 | -0.6423 | -1.3493 | -1.0645 | -0.58 | 0.56191 | 0.43 | -1.15 | -0.558 | -0.9123 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:2w:long | 154 | -0.1738 | -0.1921 | -0.2272 | -0.65 | 0.51569 | -1.39 | 0.25 | -0.1165 | -0.4438 | - | - | - | ne | odbaceno |
| commodities:REV5:4w:short | 77 | -0.402 | -0.225 | -0.5989 | -0.66 | 0.50925 | 0.11 | -0.96 | 1.5763 | -0.672 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:28d:long | 53 | -2.6728 | -6.5657 | -4.0773 | -0.69 | 0.49019 | 1.16 | -2.56 | -11.9768 | -2.9428 | 23 | 3.1775 | 0.73 | ne | odbaceno |
| crypto:HIGH52:1w:long | 291 | -0.2286 | -0.2185 | -0.3161 | -0.7 | 0.48393 | -0.32 | -0.76 | -1.4242 | -0.4986 | 287 | -0.3031 | -0.93 | ne | odbaceno |
| stocks:HIGH_BRK:10d:short | 68 | -0.9382 | -0.3385 | -1.3874 | -0.71 | 0.4777 | -0.45 | -0.55 | 0.676 | -1.2082 | - | - | - | ne | odbaceno |
| alts:REV5:2w:long | 161 | -0.2769 | -0.7683 | -0.4407 | -0.71 | 0.4777 | 0.34 | -2.58 | -0.6952 | -0.5469 | 7 | -4.588 | -2.11 | ne | odbaceno |
| commodities:LOWVOL:4w:long | 74 | -0.313 | -0.4446 | -0.4458 | -0.71 | 0.4777 | -0.36 | -0.63 | -0.1634 | -0.583 | 0 | None | None | ne | odbaceno |
| stocks:REV5:2w:long | 155 | -0.2511 | -0.5306 | -0.3586 | -0.72 | 0.47152 | 0.62 | -1.86 | -1.1737 | -0.5211 | - | - | - | ne | odbaceno |
| alts:MOM12_1:4w:long | 72 | -0.6503 | -0.2585 | -0.9827 | -0.72 | 0.47152 | -0.46 | -0.56 | -3.3318 | -0.9203 | 1 | None | None | ne | odbaceno |
| stocks:MOM12_1:1w:short | 260 | -0.1384 | 0.0405 | -0.1711 | -0.75 | 0.45325 | -0.96 | 0.09 | 0.4154 | -0.4084 | - | - | - | ne | odbaceno |
| commodities:ATTN:4w:long | 74 | -0.3541 | -0.4571 | -0.4715 | -0.75 | 0.45325 | -0.79 | -0.25 | 2.3893 | -0.6241 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:20d:long | 16 | -1.4752 | -2.6397 | -2.7164 | -0.78 | None | 0.05 | -2.31 | -6.3508 | -1.7452 | 0 | None | None | ne | premalo |
| stocks:HIGH_BRK:20d:long | 33 | -1.7145 | -1.0911 | -2.3745 | -0.79 | 0.42953 | -0.65 | -0.43 | 2.1452 | -1.9845 | - | - | - | ne | odbaceno |
| stocks:HIGH52:2w:long | 130 | -0.2553 | -0.3568 | -0.3196 | -0.83 | 0.40654 | -2.03 | 0.79 | 0.5936 | -0.5253 | - | - | - | ne | odbaceno |
| alts:SPIKE_DN:14d:long | 134 | -2.5086 | -7.4021 | -5.0494 | -0.86 | 0.38979 | -2.65 | 0.17 | -10.5601 | -2.7786 | 1 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:5d:long | 48 | -0.6318 | -0.5769 | -1.0091 | -0.87 | 0.3843 | 0.02 | -1.26 | -1.857 | -0.9018 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:14d:long | 60 | -3.0425 | -3.5846 | -4.5378 | -0.88 | 0.37886 | -0.71 | -0.51 | -10.3558 | -3.3125 | 34 | 4.1561 | 1.46 | ne | odbaceno |
| crypto:MOM12_1:2w:long | 145 | -0.5328 | -0.5767 | -0.7657 | -0.89 | 0.37347 | -0.9 | -0.38 | -1.9192 | -0.8028 | 143 | -0.0122 | -0.02 | ne | odbaceno |
| alts:SPIKE_DN:3d:long | 274 | -1.2857 | -4.5659 | -2.3559 | -0.89 | 0.37347 | -0.59 | -0.77 | -2.2848 | -1.5557 | 2 | None | None | ne | odbaceno |
| alts:MOM12_1:2w:long | 145 | -0.3999 | -0.2939 | -0.5629 | -0.92 | 0.35757 | -0.2 | -1.32 | -2.3568 | -0.6699 | 2 | None | None | ne | odbaceno |
| stocks:ATTN:4w:short | 74 | -0.47 | -0.1906 | -0.6081 | -0.93 | 0.35237 | -0.5 | -0.81 | 1.5086 | -0.74 | - | - | - | ne | odbaceno |
| stocks:SPIKE_UP:20d:short | 49 | -2.6763 | -0.7141 | -3.3923 | -0.94 | 0.34722 | -1.35 | 0.18 | 10.6128 | -2.9463 | - | - | - | ne | odbaceno |
| commodities:ATTN:2w:short | 150 | -0.2927 | -0.4411 | -0.3581 | -1.02 | 0.30773 | -1.56 | 0.09 | 0.6517 | -0.5627 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:20d:long | 42 | -2.188 | -3.7566 | -3.2323 | -1.04 | 0.29834 | -1.16 | -0.27 | -3.582 | -2.458 | - | - | - | ne | odbaceno |
| alts:MOM12_1:2w:short | 145 | -0.4557 | 0.2394 | -0.5366 | -1.04 | 0.29834 | -1.1 | -0.18 | -0.7807 | -0.7257 | 2 | None | None | ne | odbaceno |
| alts:REV5:4w:long | 80 | -0.7419 | -1.1187 | -1.0503 | -1.05 | 0.29372 | 0.07 | -1.96 | -0.3737 | -1.0119 | 4 | -5.3812 | -0.99 | ne | odbaceno |
| stocks:HIGH52:4w:short | 64 | -1.2115 | -0.1281 | -1.5042 | -1.1 | 0.27133 | -1.43 | -0.07 | 3.7141 | -1.4815 | - | - | - | ne | odbaceno |
| commodities:LOWVOL:2w:short | 150 | -0.4205 | -0.3947 | -0.5146 | -1.11 | 0.267 | -0.44 | -1.11 | -0.7105 | -0.6905 | 0 | None | None | ne | odbaceno |
| stocks:HIGH_BRK:5d:long | 134 | -0.8016 | -1.0528 | -1.0447 | -1.15 | 0.25014 | -1.06 | -0.5 | -1.5722 | -1.0716 | - | - | - | ne | odbaceno |
| stocks:VOLUP:2w:short | 154 | -0.4611 | -0.2353 | -0.5471 | -1.21 | 0.22628 | -1.23 | -0.38 | 0.0451 | -0.7311 | - | - | - | ne | odbaceno |
| stocks:BRK20:2w:short | 154 | -0.5715 | -0.2264 | -0.6425 | -1.24 | 0.21498 | -1.17 | -0.5 | -0.0872 | -0.8415 | - | - | - | ne | odbaceno |
| commodities:SPIKE_UP:10d:long | 37 | -1.3816 | -2.4676 | -1.9403 | -1.25 | 0.2113 | -1.27 | -0.66 | -3.2672 | -1.6516 | 0 | None | None | ne | odbaceno |
| alts:MOM12_1:4w:short | 72 | -1.2373 | 0.5401 | -1.4553 | -1.27 | 0.20408 | -0.89 | -0.92 | -1.6955 | -1.5073 | 1 | None | None | ne | odbaceno |
| alts:MOM12_1:1w:long | 291 | -0.2584 | -0.3591 | -0.2983 | -1.28 | 0.20055 | -0.84 | -0.98 | -1.2149 | -0.5284 | 5 | -5.6555 | -2.61 | ne | odbaceno |
| commodities:LOWVOL:2w:long | 150 | -0.2697 | -0.1717 | -0.3176 | -1.28 | 0.20055 | -0.87 | -0.94 | -0.1508 | -0.5397 | 0 | None | None | ne | odbaceno |
| alts:MOM12_1:1w:short | 291 | -0.2603 | 0.0408 | -0.2936 | -1.31 | 0.1902 | -1.9 | 0.27 | -0.0814 | -0.5303 | 5 | -2.5722 | -1.66 | ne | odbaceno |
| stocks:HIGH52:2w:short | 130 | -0.6172 | -0.4028 | -0.6911 | -1.34 | 0.18025 | -1.76 | -0.06 | 1.798 | -0.8872 | - | - | - | ne | odbaceno |
| alts:REV5:4w:short | 80 | -1.7293 | -1.3164 | -2.0789 | -1.34 | 0.18025 | -1.22 | -0.57 | 0.5259 | -1.9993 | 4 | 3.2231 | 1.23 | ne | odbaceno |
| crypto:VOLUP:2w:long | 161 | -0.8179 | -1.3898 | -1.0146 | -1.36 | 0.17383 | -0.69 | -1.35 | -0.878 | -1.0879 | 161 | -0.383 | -0.49 | ne | odbaceno |
| crypto:ATTN:2w:long | 159 | -0.9248 | -0.8493 | -1.1596 | -1.37 | 0.17069 | -0.7 | -1.5 | -5.1791 | -1.1948 | 159 | 0.5752 | 0.83 | ne | odbaceno |
| stocks:HIGH52:1w:long | 260 | -0.2295 | -0.1543 | -0.2592 | -1.38 | 0.16759 | -2.52 | 0.48 | -0.0452 | -0.4995 | - | - | - | ne | odbaceno |
| alts:HIGH_BRK:14d:long | 80 | -3.7283 | -4.0304 | -4.5704 | -1.39 | 0.16453 | -0.49 | -1.43 | -9.4025 | -3.9983 | 0 | None | None | ne | odbaceno |
| commodities:HIGH52:2w:long | 130 | -0.3916 | -0.3743 | -0.481 | -1.39 | 0.16453 | -0.62 | -1.32 | -1.8114 | -0.6616 | 0 | None | None | ne | odbaceno |
| alts:HIGH52:4w:long | 72 | -1.364 | -0.2601 | -1.6278 | -1.41 | 0.15854 | -1.03 | -0.96 | -3.4363 | -1.634 | 1 | None | None | ne | odbaceno |
| stocks:REV5:2w:short | 155 | -0.6063 | -0.4437 | -0.6932 | -1.43 | 0.15272 | -1.06 | -0.96 | 0.4246 | -0.8763 | - | - | - | ne | odbaceno |
| commodities:BRK20:2w:short | 154 | -0.4671 | -0.2168 | -0.5314 | -1.43 | 0.15272 | -0.74 | -1.25 | -1.5209 | -0.7371 | 0 | None | None | ne | odbaceno |
| commodities:SPIKE_DN:5d:short | 72 | -0.8614 | -0.8206 | -1.0795 | -1.45 | 0.14706 | -1.07 | -0.98 | -0.0097 | -1.1314 | 0 | None | None | ne | odbaceno |
| commodities:BRK20:4w:long | 76 | -0.7368 | -0.0816 | -0.8456 | -1.46 | 0.14429 | -0.98 | -1.08 | -4.1875 | -1.0068 | 0 | None | None | ne | odbaceno |
| commodities:REV5:4w:long | 77 | -0.8465 | -1.3751 | -1.0078 | -1.51 | 0.13104 | -0.83 | -1.43 | 1.2828 | -1.1165 | 0 | None | None | ne | odbaceno |
| stocks:HIGH52:1w:short | 260 | -0.3492 | -0.081 | -0.3871 | -1.53 | 0.12602 | -1.79 | -0.27 | 0.5353 | -0.6192 | - | - | - | ne | odbaceno |
| stocks:SPIKE_UP:5d:short | 202 | -1.0743 | -0.5125 | -1.2078 | -1.53 | 0.12602 | -1.09 | -1.07 | 0.0204 | -1.3443 | - | - | - | ne | odbaceno |
| commodities:REV5:2w:short | 155 | -0.4601 | -0.5759 | -0.5494 | -1.53 | 0.12602 | -1.3 | -0.85 | -0.4056 | -0.7301 | 0 | None | None | ne | odbaceno |
| stocks:BRK20:1w:short | 308 | -0.3041 | 0.0711 | -0.3428 | -1.56 | 0.11876 | -0.95 | -1.25 | -0.5714 | -0.5741 | - | - | - | ne | odbaceno |
| commodities:VOLUP:4w:long | 76 | -0.8937 | -0.5578 | -1.0572 | -1.56 | 0.11876 | -1.1 | -1.1 | -2.2489 | -1.1637 | 0 | None | None | ne | odbaceno |
| crypto:SPIKE_UP:14d:long | 110 | -2.6713 | -2.8595 | -3.1454 | -1.59 | 0.11183 | -0.21 | -2.32 | -4.4196 | -2.9413 | 65 | 2.5747 | 1.13 | ne | odbaceno |
| alts:BRK20:2w:long | 161 | -0.8137 | -1.1936 | -1.0804 | -1.61 | 0.1074 | -0.36 | -2.58 | 0.0421 | -1.0837 | 7 | 6.0498 | 1.56 | ne | odbaceno |
| stocks:ATTN:4w:long | 74 | -0.7559 | -0.8741 | -0.8873 | -1.62 | 0.10523 | -2.63 | 0.43 | 0.2611 | -1.0259 | - | - | - | ne | odbaceno |
| stocks:LOWVOL:1w:short | 300 | -0.4458 | -0.1487 | -0.4888 | -1.64 | 0.10101 | -0.91 | -1.39 | 0.5987 | -0.7158 | - | - | - | ne | odbaceno |
| commodities:MOM12_1:1w:long | 260 | -0.2901 | -0.174 | -0.3198 | -1.65 | 0.09894 | -0.17 | -2.51 | -0.8142 | -0.5601 | 0 | None | None | ne | odbaceno |
| stocks:LOWVOL:2w:short | 150 | -0.9613 | -0.2864 | -1.0809 | -1.66 | 0.09691 | -0.47 | -1.8 | 0.9837 | -1.2313 | - | - | - | ne | odbaceno |
| stocks:LOWVOL:4w:short | 74 | -2.3898 | -0.33 | -2.6844 | -1.66 | 0.09691 | -0.35 | -1.85 | 0.7701 | -2.6598 | - | - | - | ne | odbaceno |
| alts:HIGH52:4w:short | 72 | -1.7803 | -0.0809 | -2.0286 | -1.68 | 0.09296 | -0.72 | -1.8 | -4.99 | -2.0503 | 1 | None | None | ne | odbaceno |
| commodities:ATTN:1w:short | 300 | -0.2288 | -0.2611 | -0.266 | -1.69 | 0.09103 | -1.11 | -1.3 | -0.0653 | -0.4988 | 0 | None | None | ne | odbaceno |
| crypto:HIGH_BRK:7d:long | 111 | -3.2905 | -2.6808 | -3.8966 | -1.7 | 0.08913 | -2.18 | -0.16 | -10.9305 | -3.5605 | 67 | 3.1184 | 1.78 | ne | odbaceno |
| stocks:BRK20:4w:short | 76 | -1.5147 | -0.4689 | -1.752 | -1.72 | 0.08543 | -1.17 | -1.25 | -2.3169 | -1.7847 | - | - | - | ne | odbaceno |
| alts:ATTN:1w:short | 319 | -0.3619 | -0.1131 | -0.4488 | -1.73 | 0.08363 | -1.42 | -1.02 | -0.4359 | -0.6319 | 18 | 1.8584 | 1.54 | ne | odbaceno |
| commodities:VOLUP:2w:short | 154 | -0.5407 | -0.2977 | -0.6236 | -1.74 | 0.08186 | 0.17 | -2.67 | -0.2879 | -0.8107 | 0 | None | None | ne | odbaceno |
| stocks:SPIKE_DN:5d:long | 175 | -0.9984 | -1.7303 | -1.1842 | -1.75 | 0.08012 | -1.32 | -1.16 | 0.0041 | -1.2684 | - | - | - | ne | odbaceno |
| stocks:REV5:1w:short | 311 | -0.3235 | -0.1658 | -0.3522 | -1.8 | 0.07186 | -1.77 | -0.78 | 0.2388 | -0.5935 | - | - | - | ne | odbaceno |
| commodities:MOM12_1:4w:short | 64 | -1.1083 | -0.9552 | -1.2699 | -1.8 | 0.07186 | -1.82 | -0.56 | -2.3238 | -1.3783 | 0 | None | None | ne | odbaceno |
| crypto:MOM12_1:1w:long | 291 | -0.5159 | -0.937 | -0.5681 | -1.86 | 0.06289 | -0.85 | -1.94 | -1.4422 | -0.7859 | 287 | -0.2559 | -0.79 | ne | odbaceno |
| commodities:HIGH52:4w:short | 64 | -1.1682 | -1.2699 | -1.3348 | -1.87 | 0.06148 | -1.94 | -0.54 | -1.8916 | -1.4382 | 0 | None | None | ne | odbaceno |
| commodities:HIGH_BRK:20d:short | 12 | -5.9393 | -2.584 | -6.9562 | -1.95 | None | -1.71 | -1.4 | -2.1703 | -6.2093 | 0 | None | None | ne | premalo |
| commodities:REV5:1w:long | 311 | -0.3004 | -0.2273 | -0.3447 | -1.97 | 0.04884 | -1.48 | -1.3 | -1.1141 | -0.5704 | 0 | None | None | ne | odbaceno |
| commodities:VOLUP:2w:long | 154 | -0.5418 | -0.5674 | -0.6135 | -1.97 | 0.04884 | -1.41 | -1.37 | -0.2994 | -0.8118 | 0 | None | None | ne | odbaceno |
| alts:HIGH52:2w:short | 145 | -0.9502 | -0.5089 | -1.0745 | -2.0 | 0.0455 | -1.22 | -1.65 | -2.9483 | -1.2202 | 2 | None | None | ne | odbaceno |
| stocks:LOWVOL:4w:long | 74 | -1.5809 | -1.767 | -1.7773 | -2.03 | 0.04236 | -0.95 | -1.89 | 0.129 | -1.8509 | - | - | - | ne | odbaceno |
| crypto:ATTN:1w:long | 319 | -0.8347 | -1.1744 | -0.958 | -2.08 | 0.03753 | -1.46 | -1.67 | -1.7398 | -1.1047 | 319 | -0.051 | -0.13 | ne | odbaceno |
| crypto:VOLUP:4w:long | 80 | -2.5256 | -1.4585 | -3.089 | -2.11 | 0.03486 | -1.95 | -0.84 | -4.8955 | -2.7956 | 80 | -3.5945 | -1.8 | ne | odbaceno |
| commodities:HIGH_BRK:10d:short | 23 | -2.837 | -2.0238 | -3.4036 | -2.11 | None | -1.94 | -0.86 | 1.7319 | -3.107 | 0 | None | None | ne | premalo |
| alts:ATTN:4w:long | 79 | -2.2467 | -3.032 | -2.7406 | -2.15 | 0.03156 | -0.51 | -3.1 | -4.1962 | -2.5167 | 4 | -5.3177 | -5.34 | ne | odbaceno |
| stocks:LOWVOL:2w:long | 150 | -0.7414 | -1.0885 | -0.8324 | -2.17 | 0.03001 | -1.14 | -1.9 | -0.1204 | -1.0114 | - | - | - | ne | odbaceno |
| commodities:REV5:1w:short | 311 | -0.3468 | -0.3074 | -0.3769 | -2.21 | 0.02711 | -1.55 | -1.58 | -0.5961 | -0.6168 | 0 | None | None | ne | odbaceno |
| commodities:VOLUP:4w:short | 76 | -1.4019 | -0.8652 | -1.5682 | -2.28 | 0.02261 | -1.91 | -1.28 | -1.9805 | -1.6719 | 0 | None | None | da | odbaceno |
| alts:SPIKE_UP:14d:long | 160 | -3.122 | -7.0736 | -3.6532 | -2.33 | 0.01981 | -2.52 | -0.68 | -6.1271 | -3.392 | 6 | -4.9572 | -0.82 | da | odbaceno |
| stocks:LOWVOL:1w:long | 300 | -0.4072 | -0.3131 | -0.44 | -2.38 | 0.01731 | -1.78 | -1.6 | -0.0094 | -0.6772 | - | - | - | da | odbaceno |
| commodities:MOM12_1:2w:short | 130 | -0.709 | -0.6421 | -0.8051 | -2.38 | 0.01731 | -2.65 | -0.75 | -1.2617 | -0.979 | 0 | None | None | da | odbaceno |
| crypto:REV5:4w:long | 80 | -2.8881 | -2.2545 | -3.2871 | -2.39 | 0.01685 | -0.85 | -3.17 | -3.0203 | -3.1581 | 80 | 0.3315 | 0.24 | da | odbaceno |
| commodities:ATTN:1w:long | 300 | -0.2762 | -0.2804 | -0.2966 | -2.4 | 0.0164 | -2.15 | -1.19 | 0.1931 | -0.5462 | 0 | None | None | da | odbaceno |
| commodities:LOWVOL:1w:short | 300 | -0.4625 | -0.2588 | -0.4899 | -2.43 | 0.0151 | -1.77 | -1.67 | -0.4589 | -0.7325 | 0 | None | None | da | odbaceno |
| crypto:VOLUP:1w:long | 323 | -0.8709 | -1.0497 | -1.0205 | -2.44 | 0.01469 | -1.19 | -2.82 | -1.6312 | -1.1409 | 323 | -0.0472 | -0.11 | da | odbaceno |
| alts:HIGH52:1w:short | 291 | -0.499 | -0.259 | -0.5337 | -2.45 | 0.01429 | -2.67 | -0.82 | -0.3592 | -0.769 | 5 | -6.6074 | -1.39 | da | odbaceno |
| stocks:VOLUP:1w:short | 308 | -0.3863 | -0.3053 | -0.417 | -2.49 | 0.01277 | -2.15 | -1.34 | -0.1728 | -0.6563 | - | - | - | da | odbaceno |
| commodities:BRK20:2w:long | 154 | -0.6376 | -0.704 | -0.6954 | -2.51 | 0.01207 | -1.52 | -2.05 | -0.9484 | -0.9076 | 0 | None | None | da | odbaceno |
| alts:HIGH52:2w:long | 145 | -1.2123 | -0.8292 | -1.3224 | -2.54 | 0.01109 | -1.89 | -1.68 | -2.2255 | -1.4823 | 2 | None | None | da | odbaceno |
| alts:VOLUP:1w:short | 323 | -0.5253 | -0.2094 | -0.5766 | -2.58 | 0.00988 | -2.4 | -1.09 | 0.0396 | -0.7953 | 19 | 0.9099 | 0.77 | da | odbaceno |
| crypto:SPIKE_UP:7d:long | 221 | -2.5976 | -3.6381 | -2.9782 | -2.6 | 0.00932 | -0.46 | -4.28 | -6.233 | -2.8676 | 137 | -0.3594 | -0.22 | da | odbaceno |
| alts:BRK20:1w:long | 323 | -0.5922 | -0.8216 | -0.6609 | -2.67 | 0.00759 | -1.59 | -2.43 | -0.7092 | -0.8622 | 19 | -0.2665 | -0.15 | da | odbaceno |
| crypto:ATTN:4w:long | 79 | -3.1751 | -3.01 | -3.5353 | -2.71 | 0.00673 | -2.42 | -1.3 | -9.4381 | -3.4451 | 79 | 1.6169 | 0.95 | da | odbaceno |
| alts:SPIKE_DN:7d:long | 273 | -3.5645 | -6.9748 | -4.3685 | -2.78 | 0.00544 | -1.21 | -3.59 | -7.1962 | -3.8345 | 2 | None | None | da | odbaceno |
| commodities:VOLUP:1w:short | 308 | -0.3782 | -0.4249 | -0.4046 | -2.79 | 0.00527 | -2.57 | -1.28 | -0.1159 | -0.6482 | 0 | None | None | da | odbaceno |
| alts:REV5:1w:long | 323 | -0.5988 | -1.0646 | -0.7062 | -2.8 | 0.00511 | -0.98 | -3.78 | -1.0174 | -0.8688 | 19 | 1.4639 | 0.81 | da | odbaceno |
| crypto:SPIKE_DN:7d:long | 130 | -5.6274 | -7.0293 | -6.624 | -2.81 | 0.00495 | -1.1 | -2.86 | -10.5387 | -5.8974 | 53 | 0.1059 | 0.03 | da | odbaceno |
| commodities:BRK20:1w:short | 308 | -0.4277 | -0.3532 | -0.4585 | -2.89 | 0.00385 | -2.62 | -1.43 | -0.2045 | -0.6977 | 0 | None | None | da | odbaceno |
| commodities:SPIKE_UP:5d:long | 73 | -1.4409 | -2.0374 | -1.6971 | -2.93 | 0.00339 | -1.75 | -2.52 | -2.1114 | -1.7109 | 0 | None | None | da | odbaceno |
| commodities:LOWVOL:1w:long | 300 | -0.2973 | -0.2604 | -0.3146 | -2.94 | 0.00328 | -2.37 | -1.73 | -0.1828 | -0.5673 | 0 | None | None | da | odbaceno |
| alts:HIGH52:1w:long | 291 | -0.7427 | -0.8213 | -0.8413 | -2.95 | 0.00318 | -2.47 | -1.65 | -1.1839 | -1.0127 | 5 | -6.7726 | -4.15 | da | odbaceno |
| commodities:HIGH52:1w:long | 260 | -0.3806 | -0.2352 | -0.403 | -2.95 | 0.00318 | -2.16 | -2.01 | -0.8926 | -0.6506 | 0 | None | None | da | odbaceno |
| commodities:BRK20:1w:long | 308 | -0.4091 | -0.2757 | -0.4385 | -2.97 | 0.00298 | -2.78 | -1.42 | -0.1165 | -0.6791 | 0 | None | None | da | odbaceno |
| alts:VOLUP:2w:long | 161 | -1.4396 | -1.5349 | -1.6178 | -2.99 | 0.00279 | -1.45 | -3.56 | -2.2901 | -1.7096 | 7 | -0.5897 | -0.22 | da | odbaceno |
| commodities:VOLUP:1w:long | 308 | -0.4127 | -0.3094 | -0.4426 | -3.05 | 0.00229 | -2.81 | -1.4 | 0.0124 | -0.6827 | 0 | None | None | da | odbaceno |
| stocks:SPIKE_UP:10d:short | 96 | -6.5024 | -2.3061 | -6.7537 | -3.21 | 0.00133 | -2.4 | -2.16 | 1.5609 | -6.7724 | - | - | - | da | odbaceno |
| commodities:MOM12_1:1w:short | 260 | -0.4968 | -0.3555 | -0.5313 | -3.26 | 0.00111 | -2.86 | -1.69 | -1.166 | -0.7668 | 0 | None | None | da | odbaceno |
| crypto:SPIKE_DN:28d:long | 36 | -18.4836 | -20.2762 | -21.8078 | -3.45 | 0.00056 | -1.74 | -4.33 | -24.691 | -18.7536 | 12 | -5.7183 | -1.42 | da | odbaceno |
| alts:ATTN:1w:long | 319 | -1.0095 | -1.0794 | -1.1433 | -3.8 | 0.00014 | -2.04 | -3.83 | -2.2209 | -1.2795 | 18 | -0.6604 | -0.56 | da | odbaceno |
| alts:ATTN:2w:long | 159 | -1.5738 | -1.6249 | -1.6745 | -3.81 | 0.00014 | -1.37 | -4.3 | -4.5114 | -1.8438 | 7 | 1.3022 | 0.68 | da | odbaceno |
| crypto:SPIKE_DN:14d:long | 70 | -10.8763 | -12.718 | -11.7599 | -4.08 | 5e-05 | -1.74 | -5.0 | -19.5283 | -11.1463 | 30 | -5.6787 | -1.7 | da | odbaceno |
| commodities:HIGH52:2w:short | 130 | -1.3784 | -1.14 | -1.4503 | -4.1 | 4e-05 | -3.34 | -2.41 | -1.85 | -1.6484 | 0 | None | None | da | odbaceno |
| crypto:REV5:2w:long | 161 | -2.2664 | -2.6325 | -2.4158 | -4.52 | 1e-05 | -2.7 | -4.36 | -3.5841 | -2.5364 | 161 | -0.8006 | -1.24 | da | odbaceno |
| commodities:HIGH52:1w:short | 260 | -0.7253 | -0.7807 | -0.7521 | -4.53 | 1e-05 | -3.65 | -2.72 | -1.411 | -0.9953 | 0 | None | None | da | odbaceno |
| alts:SPIKE_UP:7d:long | 321 | -2.921 | -4.555 | -3.0759 | -4.76 | 0.0 | -3.77 | -2.93 | -7.7049 | -3.191 | 10 | -0.6532 | -0.13 | da | odbaceno |
| alts:VOLUP:1w:long | 323 | -1.1185 | -1.1802 | -1.1758 | -5.16 | 0.0 | -3.33 | -4.27 | -1.6546 | -1.3885 | 19 | 0.1692 | 0.1 | da | odbaceno |
| alts:SPIKE_UP:3d:long | 323 | -2.7953 | -3.6808 | -2.9551 | -5.82 | 0.0 | -6.5 | -2.01 | -5.2596 | -3.0653 | 10 | -1.2722 | -0.41 | da | odbaceno |
| crypto:REV5:1w:long | 323 | -1.4978 | -1.5817 | -1.5735 | -5.84 | 0.0 | -4.25 | -4.18 | -2.6277 | -1.7678 | 323 | -1.0253 | -3.03 | da | odbaceno |

## Opisni slucaj: GME (vlasnikov ulaz 2026-10-03)

Gde je GME po svakoj rang-porodici na poslednjoj sveci pre ulaza (2026-10-02). Percentil 1.0 = najvise u univerzumu (od 67 clanova).

| porodica | ocena | percentil |
|---|---|---|
| MOM12_1 | -0.3149 | 0.091 |
| HIGH52 | 0.9074 | 0.682 |
| REV5 | -0.056 | 0.136 |
| VOLUP | 0.0326 | 0.818 |
| BRK20 | -0.0128 | 0.636 |
| LOWVOL | -0.0261 | 0.712 |
| ATTN | 1.4911 | 0.955 |

Dogadjaji u poslednjih 10 svecâ: nijedan.

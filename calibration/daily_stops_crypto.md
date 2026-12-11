# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2884 | 0.0932, -0.48 | 0.0465, -0.67 | 0.196, -0.29 | 0.0979, -0.83 | 0.0447, -0.97 | 0.0333, -1.01 | 29.3 | 3.6 | 6.93/21.64 | 7.99/24.88 | 12.0 |
| D_MOM_L21_z0.5 | 2554 | 0.888, 2.48 | 0.296, 1.35 | 0.2852, 0.93 | 0.5833, 1.52 | 0.5711, 1.46 | 0.5296, 1.26 | 31.0 | 4.5 | 7.55/20.48 | 7.83/26.08 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5656, 2.74 | 1.0694, 1.22 | -0.0107, -0.48 | 1.4557, 1.29 | 1.4573, 1.33 | 1.4934, 1.39 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1297 | -0.0625, 0.26 | -0.0196, 0.11 | -0.2649, -0.62 | -0.063, -0.02 | -0.0609, -0.02 | -0.2578, -0.5 | 34.3 | 5.1 | 8.35/24.58 | 7.97/25.83 | 12.0 |
| D_CSM_mom_L14 | 1076 | 0.4099, 0.42 | 0.2525, 0.42 | 0.3272, 0.86 | 0.419, 0.6 | 0.4058, 0.58 | 0.2726, 0.33 | 34.9 | 5.0 | 7.89/25.34 | 8.29/28.34 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.5592, 1.0 | -0.0359, 0.05 | -0.0316, -0.11 | -0.0128, 0.1 | -0.008, 0.1 | -0.0455, 0.11 | 36.0 | 5.1 | 8.3/25.33 | 8.7/26.83 | 12.0 |

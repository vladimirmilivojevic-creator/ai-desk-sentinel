# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2894 | 0.0464, -0.49 | -0.0288, -0.78 | 0.1273, -0.43 | 0.0542, -0.84 | 0.0017, -0.98 | -0.0096, -1.02 | 29.4 | 3.5 | 7.01/21.63 | 7.99/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2579 | 0.8098, 2.39 | 0.226, 1.2 | 0.1944, 0.69 | 0.5202, 1.45 | 0.5081, 1.39 | 0.467, 1.19 | 31.1 | 4.5 | 7.62/20.42 | 7.78/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 740 | 2.5101, 2.79 | 1.0173, 1.23 | -0.0487, -0.47 | 1.4039, 1.34 | 1.4055, 1.39 | 1.4415, 1.44 | 35.0 | 8.8 | 8.36/22.07 | 9.25/33.89 | 12.0 |
| D_CSM_mom_L7 | 1307 | -0.0296, 0.38 | -0.0175, 0.18 | -0.2509, -0.54 | -0.0215, 0.11 | -0.0174, 0.12 | -0.2129, -0.35 | 34.4 | 5.1 | 8.34/24.58 | 8.03/25.78 | 12.0 |
| D_CSM_mom_L14 | 1083 | 0.4062, 0.45 | 0.2134, 0.42 | 0.25, 0.69 | 0.3978, 0.58 | 0.3891, 0.57 | 0.2566, 0.32 | 35.1 | 5.0 | 8.01/25.57 | 8.45/28.34 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.5438, 0.94 | -0.0568, -0.04 | -0.0479, -0.21 | 0.0002, 0.08 | 0.0029, 0.07 | -0.0346, 0.09 | 36.5 | 5.1 | 8.39/25.58 | 8.75/26.83 | 12.0 |

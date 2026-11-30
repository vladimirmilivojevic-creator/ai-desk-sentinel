# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2862 | 0.1203, -0.44 | 0.059, -0.68 | 0.1967, -0.38 | 0.1285, -0.79 | 0.0751, -0.92 | 0.0637, -0.97 | 29.0 | 3.6 | 6.92/21.53 | 7.93/24.81 | 12.0 |
| D_MOM_L21_z0.5 | 2532 | 0.725, 2.19 | 0.1638, 1.04 | 0.1247, 0.52 | 0.4411, 1.24 | 0.4288, 1.18 | 0.3868, 0.98 | 31.2 | 4.5 | 7.58/20.52 | 7.7/25.61 | 12.0 |
| D_MOM_L14_z1.0 | 735 | 2.5654, 2.75 | 1.0713, 1.23 | -0.0079, -0.47 | 1.457, 1.29 | 1.4587, 1.34 | 1.4947, 1.4 | 34.7 | 8.8 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1295 | 0.0228, 0.45 | 0.0366, 0.22 | -0.2418, -0.6 | 0.0319, 0.18 | 0.034, 0.18 | -0.1631, -0.3 | 33.5 | 5.0 | 8.17/24.24 | 7.92/25.78 | 12.0 |
| D_CSM_mom_L14 | 1070 | 0.5434, 0.54 | 0.3358, 0.5 | 0.3717, 0.9 | 0.5596, 0.74 | 0.5488, 0.73 | 0.4142, 0.48 | 34.1 | 5.0 | 7.86/24.51 | 8.29/28.34 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.6033, 1.06 | 0.0919, 0.32 | 0.0333, 0.04 | 0.0946, 0.31 | 0.0931, 0.31 | 0.0555, 0.31 | 35.5 | 5.3 | 8.17/24.88 | 8.67/26.87 | 12.0 |

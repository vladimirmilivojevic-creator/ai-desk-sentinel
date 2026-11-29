# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2862 | 0.123, -0.43 | 0.0672, -0.64 | 0.2024, -0.35 | 0.1312, -0.78 | 0.0778, -0.91 | 0.0664, -0.96 | 29.0 | 3.6 | 6.91/21.53 | 7.93/24.81 | 12.0 |
| D_MOM_L21_z0.5 | 2528 | 0.7234, 2.19 | 0.1613, 1.05 | 0.1405, 0.55 | 0.4391, 1.24 | 0.4267, 1.18 | 0.3847, 0.98 | 31.2 | 4.5 | 7.57/20.52 | 7.7/25.61 | 12.0 |
| D_MOM_L14_z1.0 | 735 | 2.5654, 2.75 | 1.0713, 1.23 | -0.0079, -0.47 | 1.457, 1.29 | 1.4587, 1.34 | 1.4947, 1.4 | 34.7 | 8.8 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1293 | 0.0075, 0.39 | 0.0212, 0.14 | -0.2303, -0.56 | 0.0166, 0.11 | 0.0187, 0.12 | -0.1786, -0.36 | 33.6 | 5.1 | 8.17/24.24 | 7.92/25.74 | 12.0 |
| D_CSM_mom_L14 | 1069 | 0.5458, 0.5 | 0.3383, 0.47 | 0.3769, 0.85 | 0.562, 0.71 | 0.5511, 0.69 | 0.4165, 0.44 | 34.2 | 5.0 | 7.86/24.51 | 8.22/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.5865, 1.04 | 0.0696, 0.31 | 0.0253, 0.02 | 0.0705, 0.28 | 0.0716, 0.28 | 0.034, 0.28 | 35.4 | 5.1 | 8.17/24.88 | 8.61/26.83 | 12.0 |

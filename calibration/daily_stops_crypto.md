# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2889 | 0.0544, -0.53 | 0.016, -0.7 | 0.174, -0.32 | 0.0622, -0.88 | 0.0096, -1.01 | -0.0016, -1.06 | 29.3 | 3.6 | 6.95/21.66 | 8.01/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2568 | 0.8938, 2.44 | 0.2981, 1.3 | 0.2902, 0.9 | 0.5905, 1.48 | 0.5784, 1.42 | 0.5371, 1.22 | 30.9 | 4.5 | 7.53/20.41 | 7.82/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5691, 2.74 | 1.0708, 1.22 | -0.0022, -0.44 | 1.4576, 1.28 | 1.4593, 1.33 | 1.4954, 1.39 | 34.8 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1301 | -0.1038, 0.23 | -0.0528, 0.02 | -0.2822, -0.68 | -0.093, -0.04 | -0.0909, -0.03 | -0.2873, -0.52 | 34.5 | 5.1 | 8.36/24.58 | 7.92/25.83 | 12.0 |
| D_CSM_mom_L14 | 1078 | 0.4084, 0.42 | 0.2209, 0.39 | 0.2898, 0.79 | 0.4103, 0.58 | 0.4034, 0.58 | 0.27, 0.32 | 35.0 | 5.0 | 7.94/25.34 | 8.3/28.47 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.463, 0.84 | -0.0929, -0.05 | -0.0756, -0.21 | -0.0778, -0.02 | -0.0701, -0.02 | -0.1076, 0.0 | 36.4 | 5.1 | 8.39/25.58 | 8.67/26.83 | 12.0 |

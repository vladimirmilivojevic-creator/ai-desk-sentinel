# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2884 | 0.1057, -0.45 | 0.0513, -0.66 | 0.1955, -0.29 | 0.1084, -0.81 | 0.055, -0.94 | 0.0437, -0.98 | 29.3 | 3.6 | 6.93/21.63 | 7.99/24.88 | 12.0 |
| D_MOM_L21_z0.5 | 2554 | 0.88, 2.46 | 0.2873, 1.32 | 0.266, 0.86 | 0.5749, 1.5 | 0.5627, 1.44 | 0.5212, 1.24 | 31.0 | 4.5 | 7.55/20.48 | 7.81/26.04 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5677, 2.75 | 1.0715, 1.22 | -0.0104, -0.48 | 1.4578, 1.29 | 1.4595, 1.34 | 1.4956, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1296 | -0.0204, 0.41 | 0.0001, 0.17 | -0.2533, -0.55 | -0.0255, 0.11 | -0.0234, 0.12 | -0.2204, -0.36 | 34.2 | 5.1 | 8.34/24.58 | 7.94/25.83 | 12.0 |
| D_CSM_mom_L14 | 1077 | 0.4424, 0.46 | 0.2554, 0.44 | 0.3242, 0.86 | 0.4461, 0.64 | 0.433, 0.62 | 0.2997, 0.37 | 34.9 | 5.0 | 7.89/25.33 | 8.22/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.5866, 1.06 | -0.0343, 0.08 | -0.0361, -0.08 | 0.0056, 0.15 | 0.0133, 0.15 | -0.0243, 0.16 | 36.1 | 5.1 | 8.3/25.31 | 8.67/26.83 | 12.0 |

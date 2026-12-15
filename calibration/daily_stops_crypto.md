# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2891 | 0.0667, -0.51 | 0.0195, -0.69 | 0.1652, -0.31 | 0.0745, -0.86 | 0.0216, -1.0 | 0.0103, -1.04 | 29.3 | 3.6 | 6.95/21.64 | 8.0/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2560 | 0.8716, 2.4 | 0.2775, 1.24 | 0.2724, 0.85 | 0.567, 1.43 | 0.5533, 1.36 | 0.5119, 1.17 | 31.1 | 4.5 | 7.57/20.48 | 7.82/26.04 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5615, 2.73 | 1.0554, 1.17 | -0.0107, -0.48 | 1.4516, 1.27 | 1.4532, 1.32 | 1.4893, 1.38 | 34.9 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1301 | -0.0996, 0.19 | -0.0362, 0.06 | -0.2607, -0.64 | -0.0794, -0.06 | -0.0799, -0.06 | -0.2764, -0.54 | 34.5 | 5.1 | 8.35/24.59 | 7.95/25.83 | 12.0 |
| D_CSM_mom_L14 | 1076 | 0.4068, 0.42 | 0.2503, 0.41 | 0.3224, 0.85 | 0.42, 0.58 | 0.41, 0.58 | 0.2764, 0.32 | 35.1 | 5.1 | 7.92/25.57 | 8.3/28.53 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4922, 0.85 | -0.0567, -0.02 | -0.047, -0.19 | -0.0426, 0.0 | -0.0442, -0.0 | -0.0816, 0.01 | 36.4 | 5.2 | 8.39/25.58 | 8.7/26.87 | 12.0 |

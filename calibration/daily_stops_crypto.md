# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2895 | 0.0477, -0.53 | 0.0012, -0.77 | 0.1681, -0.38 | 0.0556, -0.89 | 0.003, -1.02 | -0.0082, -1.06 | 29.3 | 3.5 | 6.96/21.64 | 7.99/24.73 | 12.0 |
| D_MOM_L21_z0.5 | 2569 | 0.8877, 2.42 | 0.2908, 1.27 | 0.2835, 0.85 | 0.5847, 1.46 | 0.5726, 1.4 | 0.5313, 1.2 | 30.9 | 4.5 | 7.53/20.41 | 7.82/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5691, 2.74 | 1.0708, 1.22 | -0.0022, -0.44 | 1.4576, 1.28 | 1.4593, 1.33 | 1.4954, 1.39 | 34.8 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1299 | -0.0897, 0.2 | -0.0403, 0.04 | -0.2775, -0.7 | -0.0809, -0.07 | -0.0767, -0.06 | -0.2733, -0.54 | 34.4 | 5.1 | 8.36/24.58 | 7.95/25.83 | 12.0 |
| D_CSM_mom_L14 | 1079 | 0.3956, 0.43 | 0.215, 0.39 | 0.2886, 0.79 | 0.3902, 0.57 | 0.3833, 0.57 | 0.25, 0.31 | 35.0 | 5.0 | 7.92/25.33 | 8.3/28.34 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4585, 0.84 | -0.0866, -0.05 | -0.0692, -0.22 | -0.0795, -0.02 | -0.0747, -0.02 | -0.1121, -0.0 | 36.3 | 5.1 | 8.39/25.58 | 8.7/26.83 | 12.0 |

# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2889 | 0.0545, -0.56 | 0.0104, -0.74 | 0.1626, -0.34 | 0.0635, -0.91 | 0.0093, -1.05 | -0.002, -1.09 | 29.3 | 3.6 | 6.95/21.64 | 7.99/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2557 | 0.8749, 2.42 | 0.2854, 1.28 | 0.2756, 0.87 | 0.572, 1.46 | 0.5583, 1.4 | 0.5169, 1.2 | 31.0 | 4.5 | 7.57/20.48 | 7.82/26.04 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5615, 2.73 | 1.0554, 1.17 | -0.0107, -0.48 | 1.4516, 1.27 | 1.4532, 1.32 | 1.4893, 1.38 | 34.9 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1302 | -0.1095, 0.14 | -0.024, 0.08 | -0.2592, -0.64 | -0.0865, -0.09 | -0.09, -0.1 | -0.2865, -0.58 | 34.4 | 5.1 | 8.36/24.59 | 7.95/25.83 | 12.0 |
| D_CSM_mom_L14 | 1076 | 0.4115, 0.4 | 0.2668, 0.41 | 0.3217, 0.82 | 0.4218, 0.56 | 0.411, 0.55 | 0.2776, 0.3 | 34.8 | 5.1 | 7.92/25.57 | 8.29/28.53 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4871, 0.86 | -0.0423, 0.01 | -0.0485, -0.16 | -0.0448, 0.02 | -0.0463, 0.01 | -0.0838, 0.03 | 36.2 | 5.2 | 8.39/25.58 | 8.7/26.87 | 12.0 |

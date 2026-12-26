# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2905 | 0.0185, -0.56 | -0.058, -0.94 | 0.104, -0.57 | 0.0227, -0.92 | -0.0287, -1.05 | -0.0399, -1.1 | 29.6 | 3.5 | 7.02/21.63 | 7.95/24.6 | 12.0 |
| D_MOM_L21_z0.5 | 2572 | 0.839, 2.36 | 0.2361, 1.2 | 0.2045, 0.7 | 0.5348, 1.4 | 0.5227, 1.34 | 0.4815, 1.14 | 31.1 | 4.5 | 7.63/20.41 | 7.78/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 737 | 2.518, 2.68 | 1.0285, 1.13 | -0.0401, -0.57 | 1.4088, 1.23 | 1.4105, 1.28 | 1.4465, 1.34 | 35.0 | 8.8 | 8.37/22.07 | 9.25/33.89 | 12.0 |
| D_CSM_mom_L7 | 1303 | -0.0696, 0.25 | -0.0489, 0.04 | -0.2836, -0.72 | -0.0672, -0.02 | -0.0631, -0.01 | -0.2589, -0.49 | 34.5 | 5.1 | 8.36/24.58 | 7.97/25.78 | 12.0 |
| D_CSM_mom_L14 | 1082 | 0.3735, 0.34 | 0.1774, 0.27 | 0.2472, 0.65 | 0.3651, 0.46 | 0.3565, 0.46 | 0.2237, 0.2 | 35.3 | 5.0 | 8.0/25.57 | 8.39/28.34 | 12.0 |
| D_CSM_mom_L30 | 919 | 0.5322, 0.93 | -0.046, -0.02 | -0.0441, -0.21 | -0.0177, 0.05 | -0.015, 0.05 | -0.0526, 0.06 | 36.4 | 5.1 | 8.39/25.63 | 8.82/26.83 | 12.0 |

# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 293 | -0.5092, -0.94 | -1.015, -1.91 | -0.6278, -1.3 | -0.769, -1.46 | -0.726, -1.44 | -0.6173, -1.16 | 25.4 | 0.4 | 5.13/15.03 | 4.17/15.54 | 10.55 |
| D_MOM_L21_z0.5 | 246 | 0.7184, 1.44 | 0.527, 0.99 | 0.6441, 1.27 | 0.546, 1.17 | 0.5186, 1.11 | 0.6449, 1.2 | 22.4 | 0.4 | 4.54/14.55 | 4.64/17.39 | 10.57 |
| D_MOM_L14_z1.0 | 78 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 187 | -0.8157, -0.77 | -0.8045, -0.89 | -0.9273, -1.45 | -0.7432, -0.79 | -0.7609, -0.82 | -0.5938, -0.63 | 23.9 | 1.1 | 5.46/17.26 | 3.71/15.62 | 11.56 |
| D_CSM_mom_L14 | 155 | 0.449, 0.64 | -0.2805, -0.43 | -0.0442, -0.06 | 0.1625, 0.38 | 0.1886, 0.37 | 0.3806, 0.56 | 25.7 | 1.3 | 5.26/16.06 | 4.16/18.13 | 11.61 |
| D_CSM_mom_L30 | 129 | 0.4566, -0.31 | -0.0019, -0.48 | 0.3083, 0.1 | -0.0515, -0.69 | 0.041, -0.56 | 0.2884, -0.34 | 21.8 | 0.8 | 4.55/15.36 | 5.33/17.44 | 10.67 |

# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 295 | -0.6136, -1.03 | -1.1122, -2.01 | -0.7254, -1.41 | -0.8697, -1.56 | -0.8273, -1.53 | -0.7201, -1.25 | 25.0 | 0.4 | 5.27/14.77 | 4.17/15.42 | 10.66 |
| D_MOM_L21_z0.5 | 247 | 0.7184, 1.44 | 0.527, 0.99 | 0.6441, 1.27 | 0.546, 1.17 | 0.5186, 1.11 | 0.6449, 1.2 | 22.4 | 0.4 | 4.54/14.55 | 4.64/17.39 | 10.49 |
| D_MOM_L14_z1.0 | 78 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 189 | -0.7852, -0.76 | -0.7742, -0.88 | -0.8905, -1.43 | -0.7139, -0.78 | -0.7313, -0.81 | -0.567, -0.62 | 23.5 | 1.1 | 5.45/16.5 | 3.82/15.49 | 11.5 |
| D_CSM_mom_L14 | 157 | 0.449, 0.64 | -0.2805, -0.43 | -0.0442, -0.06 | 0.1625, 0.38 | 0.1886, 0.37 | 0.3806, 0.56 | 25.7 | 1.3 | 5.26/16.06 | 4.16/18.13 | 11.61 |
| D_CSM_mom_L30 | 130 | 0.3359, -0.46 | -0.0754, -0.61 | 0.261, 0.01 | -0.1676, -0.86 | -0.0764, -0.74 | 0.169, -0.5 | 22.4 | 0.8 | 4.55/15.46 | 5.22/17.44 | 10.67 |

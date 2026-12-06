# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 291 | -0.4969, -0.89 | -1.0045, -1.86 | -0.6192, -1.26 | -0.7576, -1.42 | -0.7145, -1.4 | -0.6053, -1.12 | 25.4 | 0.4 | 5.13/15.03 | 4.17/15.54 | 10.55 |
| D_MOM_L21_z0.5 | 245 | 0.6869, 1.36 | 0.4947, 0.9 | 0.6122, 1.17 | 0.5138, 1.08 | 0.4863, 1.02 | 0.6131, 1.12 | 22.5 | 0.4 | 4.54/14.63 | 4.64/17.39 | 10.49 |
| D_MOM_L14_z1.0 | 78 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 186 | -0.969, -0.91 | -0.9576, -1.06 | -1.0825, -1.68 | -0.8953, -0.94 | -0.9133, -0.97 | -0.7433, -0.76 | 24.3 | 1.1 | 5.46/17.26 | 3.62/14.58 | 11.53 |
| D_CSM_mom_L14 | 154 | 0.3454, 0.47 | -0.3123, -0.63 | -0.0941, -0.29 | 0.0531, 0.17 | 0.0797, 0.17 | 0.2756, 0.4 | 25.5 | 1.3 | 5.12/16.06 | 4.07/18.13 | 11.6 |
| D_CSM_mom_L30 | 129 | 0.4827, -0.28 | 0.0205, -0.44 | 0.3569, 0.2 | -0.0295, -0.66 | 0.0637, -0.53 | 0.3131, -0.31 | 22.0 | 0.8 | 4.48/15.36 | 5.33/17.44 | 10.67 |

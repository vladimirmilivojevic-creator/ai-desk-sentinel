# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 303 | -0.6634, -1.12 | -1.1938, -2.17 | -0.7686, -1.5 | -0.9853, -1.79 | -0.9447, -1.77 | -0.8418, -1.48 | 25.3 | 0.3 | 5.33/15.09 | 4.19/15.21 | 10.66 |
| D_MOM_L21_z0.5 | 254 | 0.7905, 1.49 | 0.5864, 0.99 | 0.7167, 1.32 | 0.5726, 1.06 | 0.546, 1.0 | 0.6687, 1.1 | 22.2 | 0.4 | 4.54/14.63 | 4.76/17.44 | 10.48 |
| D_MOM_L14_z1.0 | 79 | -0.6451, -0.16 | -0.4135, 0.13 | -0.4673, -0.36 | -0.5217, -0.08 | -0.6632, -0.18 | -0.6632, -0.18 | 20.5 | 0.0 | 5.12/13.52 | 3.46/14.43 | 9.76 |
| D_CSM_mom_L7 | 197 | -0.8734, -0.86 | -0.8869, -1.03 | -0.9358, -1.5 | -0.8542, -0.97 | -0.871, -1.01 | -0.7127, -0.81 | 24.2 | 1.1 | 5.46/17.31 | 3.93/15.62 | 11.6 |
| D_CSM_mom_L14 | 162 | 0.3739, 0.57 | -0.4241, -0.69 | -0.147, -0.28 | 0.0347, 0.24 | 0.0598, 0.23 | 0.2445, 0.44 | 25.9 | 1.3 | 5.27/17.02 | 4.36/18.13 | 11.84 |
| D_CSM_mom_L30 | 134 | 0.4601, -0.39 | -0.0466, -0.58 | 0.1476, -0.06 | -0.024, -0.78 | 0.0636, -0.65 | 0.2996, -0.42 | 22.3 | 0.8 | 4.55/15.46 | 5.44/17.44 | 10.7 |

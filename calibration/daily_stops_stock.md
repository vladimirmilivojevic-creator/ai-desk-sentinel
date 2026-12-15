# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 301 | -0.687, -1.2 | -1.2192, -2.27 | -0.7926, -1.6 | -1.01, -1.88 | -0.9692, -1.85 | -0.866, -1.56 | 25.4 | 0.3 | 5.27/15.09 | 4.19/15.21 | 10.66 |
| D_MOM_L21_z0.5 | 251 | 0.7591, 1.4 | 0.5541, 0.9 | 0.6849, 1.22 | 0.5402, 0.98 | 0.5135, 0.92 | 0.6367, 1.02 | 22.3 | 0.4 | 4.42/14.63 | 4.74/17.44 | 10.49 |
| D_MOM_L14_z1.0 | 79 | -0.6451, -0.16 | -0.4135, 0.13 | -0.4673, -0.36 | -0.5217, -0.08 | -0.6632, -0.18 | -0.6632, -0.18 | 20.5 | 0.0 | 5.12/13.52 | 3.46/14.43 | 9.76 |
| D_CSM_mom_L7 | 194 | -0.9233, -0.94 | -0.9369, -1.14 | -0.986, -1.64 | -0.904, -1.07 | -0.9209, -1.1 | -0.7618, -0.89 | 24.3 | 1.1 | 5.45/17.31 | 3.82/15.62 | 11.6 |
| D_CSM_mom_L14 | 160 | 0.4278, 0.64 | -0.3752, -0.6 | -0.0955, -0.17 | 0.0864, 0.32 | 0.1117, 0.32 | 0.2976, 0.51 | 26.1 | 1.3 | 5.26/17.02 | 4.24/18.13 | 11.84 |
| D_CSM_mom_L30 | 133 | 0.4601, -0.39 | -0.0466, -0.58 | 0.1476, -0.06 | -0.024, -0.78 | 0.0636, -0.65 | 0.2996, -0.42 | 22.3 | 0.8 | 4.55/15.46 | 5.44/17.44 | 10.73 |

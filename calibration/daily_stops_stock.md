# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 305 | -0.6634, -1.12 | -1.1938, -2.17 | -0.7686, -1.5 | -0.9853, -1.79 | -0.9447, -1.77 | -0.8418, -1.48 | 25.3 | 0.3 | 5.33/15.09 | 4.19/15.21 | 10.7 |
| D_MOM_L21_z0.5 | 255 | 0.8167, 1.56 | 0.6134, 1.07 | 0.7431, 1.41 | 0.5996, 1.14 | 0.5731, 1.08 | 0.6953, 1.17 | 22.1 | 0.4 | 4.42/14.63 | 4.76/17.44 | 10.49 |
| D_MOM_L14_z1.0 | 79 | -0.6451, -0.16 | -0.4135, 0.13 | -0.4673, -0.36 | -0.5217, -0.08 | -0.6632, -0.18 | -0.6632, -0.18 | 20.5 | 0.0 | 5.12/13.52 | 3.46/14.43 | 9.76 |
| D_CSM_mom_L7 | 198 | -0.8348, -0.83 | -0.8482, -1.0 | -0.8966, -1.46 | -0.8158, -0.94 | -0.8324, -0.98 | -0.6758, -0.78 | 24.0 | 1.0 | 5.49/17.26 | 3.93/15.49 | 11.73 |
| D_CSM_mom_L14 | 162 | 0.4295, 0.64 | -0.3635, -0.58 | -0.0881, -0.16 | 0.0924, 0.33 | 0.1173, 0.33 | 0.3009, 0.52 | 25.8 | 1.3 | 5.27/17.02 | 4.36/18.13 | 11.84 |
| D_CSM_mom_L30 | 134 | 0.4601, -0.39 | -0.0466, -0.58 | 0.1476, -0.06 | -0.024, -0.78 | 0.0636, -0.65 | 0.2996, -0.42 | 22.3 | 0.8 | 4.55/15.46 | 5.44/17.44 | 10.7 |

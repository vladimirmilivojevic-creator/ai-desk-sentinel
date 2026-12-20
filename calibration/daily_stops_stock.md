# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 313 | -0.7343, -1.21 | -1.2524, -2.32 | -0.8078, -1.61 | -1.0448, -1.87 | -1.0048, -1.85 | -0.9036, -1.56 | 25.6 | 0.3 | 5.27/15.09 | 4.17/14.43 | 10.7 |
| D_MOM_L21_z0.5 | 260 | 0.8677, 1.71 | 0.666, 1.23 | 0.7947, 1.58 | 0.6523, 1.29 | 0.626, 1.22 | 0.7473, 1.31 | 21.9 | 0.4 | 4.34/14.55 | 4.83/17.39 | 10.57 |
| D_MOM_L14_z1.0 | 82 | -0.6451, -0.16 | -0.4135, 0.13 | -0.4673, -0.36 | -0.5217, -0.08 | -0.6632, -0.18 | -0.6632, -0.18 | 20.5 | 0.0 | 5.12/13.52 | 3.46/14.43 | 9.78 |
| D_CSM_mom_L7 | 201 | -0.9134, -0.91 | -0.9656, -1.13 | -0.9722, -1.57 | -0.8946, -1.03 | -0.911, -1.06 | -0.756, -0.86 | 24.7 | 1.0 | 5.56/17.31 | 3.93/15.49 | 11.92 |
| D_CSM_mom_L14 | 167 | 0.4295, 0.64 | -0.3635, -0.58 | -0.0881, -0.16 | 0.0924, 0.33 | 0.1173, 0.33 | 0.3009, 0.52 | 25.8 | 1.3 | 5.27/17.02 | 4.36/18.13 | 11.97 |
| D_CSM_mom_L30 | 138 | 0.5176, -0.35 | -0.0154, -0.56 | 0.2045, -0.01 | 0.0444, -0.74 | 0.1301, -0.61 | 0.3608, -0.39 | 22.6 | 0.8 | 4.48/15.36 | 5.44/17.08 | 10.83 |

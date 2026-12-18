# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 307 | -0.7394, -1.22 | -1.2316, -2.24 | -0.7973, -1.55 | -1.052, -1.88 | -1.0118, -1.85 | -0.9099, -1.56 | 25.4 | 0.3 | 5.27/15.28 | 4.19/15.21 | 10.72 |
| D_MOM_L21_z0.5 | 256 | 0.8496, 1.65 | 0.6471, 1.17 | 0.7764, 1.52 | 0.6334, 1.23 | 0.607, 1.17 | 0.7287, 1.26 | 22.0 | 0.4 | 4.42/14.63 | 4.83/17.44 | 10.48 |
| D_MOM_L14_z1.0 | 79 | -0.6451, -0.16 | -0.4135, 0.13 | -0.4673, -0.36 | -0.5217, -0.08 | -0.6632, -0.18 | -0.6632, -0.18 | 20.5 | 0.0 | 5.12/13.52 | 3.46/14.43 | 9.76 |
| D_CSM_mom_L7 | 199 | -0.9134, -0.91 | -0.9656, -1.13 | -0.9722, -1.57 | -0.8946, -1.03 | -0.911, -1.06 | -0.756, -0.86 | 24.7 | 1.0 | 5.56/17.31 | 3.93/15.49 | 11.86 |
| D_CSM_mom_L14 | 165 | 0.4295, 0.64 | -0.3635, -0.58 | -0.0881, -0.16 | 0.0924, 0.33 | 0.1173, 0.33 | 0.3009, 0.52 | 25.8 | 1.3 | 5.27/17.02 | 4.36/18.13 | 11.97 |
| D_CSM_mom_L30 | 135 | 0.4601, -0.39 | -0.0466, -0.58 | 0.1476, -0.06 | -0.024, -0.78 | 0.0636, -0.65 | 0.2996, -0.42 | 22.3 | 0.8 | 4.55/15.46 | 5.44/17.44 | 10.73 |

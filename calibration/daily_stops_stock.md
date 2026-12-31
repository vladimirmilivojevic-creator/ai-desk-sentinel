# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 326 | -0.7926, -1.4 | -1.2411, -2.45 | -0.7906, -1.7 | -1.1215, -2.11 | -1.0841, -2.08 | -0.9895, -1.78 | 24.8 | 0.3 | 5.16/15.28 | 4.14/14.43 | 10.71 |
| D_MOM_L21_z0.5 | 270 | 0.7309, 1.39 | 0.5422, 0.93 | 0.7118, 1.37 | 0.5047, 0.91 | 0.4795, 0.86 | 0.5956, 0.96 | 22.1 | 0.4 | 4.42/14.63 | 4.83/17.39 | 10.65 |
| D_MOM_L14_z1.0 | 89 | -0.6346, -0.22 | -0.4144, 0.07 | -0.4655, -0.42 | -0.5172, -0.13 | -0.6518, -0.23 | -0.6518, -0.23 | 19.5 | 0.0 | 4.72/12.72 | 3.49/13.87 | 9.28 |
| D_CSM_mom_L7 | 215 | -1.0636, -1.2 | -1.0889, -1.42 | -1.0087, -1.79 | -1.0538, -1.35 | -1.0691, -1.38 | -0.9245, -1.17 | 25.0 | 1.0 | 5.65/17.31 | 3.82/15.49 | 11.99 |
| D_CSM_mom_L14 | 180 | 0.1738, 0.53 | -0.5542, -0.73 | -0.2409, -0.27 | -0.136, 0.19 | -0.1131, 0.19 | 0.0556, 0.4 | 25.4 | 1.2 | 5.26/16.64 | 4.36/17.65 | 11.93 |
| D_CSM_mom_L30 | 146 | 0.4604, -0.35 | -0.0476, -0.55 | 0.1881, 0.01 | 0.0141, -0.73 | 0.0949, -0.6 | 0.3125, -0.38 | 22.0 | 0.7 | 4.19/15.35 | 5.44/16.54 | 10.83 |

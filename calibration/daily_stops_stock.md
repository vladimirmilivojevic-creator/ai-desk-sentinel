# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 328 | -0.7918, -1.41 | -1.2361, -2.46 | -0.7898, -1.71 | -1.1176, -2.11 | -1.0806, -2.09 | -0.9869, -1.79 | 24.6 | 0.3 | 5.12/15.28 | 4.12/14.43 | 10.71 |
| D_MOM_L21_z0.5 | 271 | 0.7014, 1.36 | 0.514, 0.9 | 0.6835, 1.33 | 0.4768, 0.88 | 0.4518, 0.82 | 0.5671, 0.93 | 22.0 | 0.4 | 4.42/14.63 | 4.76/17.39 | 10.65 |
| D_MOM_L14_z1.0 | 89 | -0.6506, -0.24 | -0.4356, 0.05 | -0.4855, -0.45 | -0.536, -0.16 | -0.6674, -0.25 | -0.6674, -0.25 | 19.0 | 0.0 | 4.48/12.72 | 3.46/13.87 | 9.28 |
| D_CSM_mom_L7 | 217 | -1.0944, -1.27 | -1.1196, -1.5 | -1.0433, -1.9 | -1.0846, -1.42 | -1.0999, -1.45 | -0.956, -1.23 | 24.9 | 1.0 | 5.65/17.31 | 3.79/15.49 | 11.99 |
| D_CSM_mom_L14 | 181 | 0.1084, 0.48 | -0.6113, -0.79 | -0.2988, -0.34 | -0.1978, 0.13 | -0.1752, 0.13 | -0.0084, 0.36 | 25.1 | 1.1 | 5.26/16.64 | 4.24/17.65 | 11.97 |
| D_CSM_mom_L30 | 147 | 0.4604, -0.35 | -0.0476, -0.55 | 0.1881, 0.01 | 0.0141, -0.73 | 0.0949, -0.6 | 0.3125, -0.38 | 22.0 | 0.7 | 4.19/15.35 | 5.44/16.54 | 10.93 |

# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 331 | -0.7918, -1.41 | -1.2361, -2.46 | -0.7898, -1.71 | -1.1176, -2.11 | -1.0806, -2.09 | -0.9869, -1.79 | 24.6 | 0.3 | 5.12/15.28 | 4.12/14.43 | 10.66 |
| D_MOM_L21_z0.5 | 273 | 0.6247, 1.25 | 0.4387, 0.79 | 0.6244, 1.24 | 0.4018, 0.78 | 0.377, 0.72 | 0.4914, 0.83 | 21.8 | 0.4 | 4.54/14.63 | 4.74/17.39 | 10.49 |
| D_MOM_L14_z1.0 | 89 | -0.7349, -0.32 | -0.5248, -0.04 | -0.5567, -0.52 | -0.6229, -0.24 | -0.7512, -0.33 | -0.7512, -0.33 | 18.6 | 0.0 | 4.48/12.72 | 3.46/13.87 | 9.28 |
| D_CSM_mom_L7 | 218 | -1.0726, -1.24 | -1.0977, -1.46 | -1.0217, -1.85 | -1.0629, -1.39 | -1.078, -1.41 | -0.9348, -1.2 | 24.8 | 1.0 | 5.65/17.31 | 3.82/15.49 | 11.98 |
| D_CSM_mom_L14 | 181 | 0.1685, 0.52 | -0.543, -0.73 | -0.2341, -0.27 | -0.1343, 0.19 | -0.1119, 0.19 | 0.053, 0.4 | 24.9 | 1.1 | 5.13/16.64 | 4.24/17.65 | 11.97 |
| D_CSM_mom_L30 | 147 | 0.4643, -0.34 | -0.0336, -0.54 | 0.2232, 0.04 | 0.0303, -0.72 | 0.1089, -0.6 | 0.3204, -0.37 | 22.1 | 0.7 | 3.99/15.35 | 5.44/16.54 | 10.93 |

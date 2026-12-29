# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 325 | -0.7577, -1.35 | -1.2132, -2.39 | -0.7531, -1.62 | -1.0917, -2.05 | -1.0538, -2.02 | -0.9577, -1.73 | 25.2 | 0.3 | 5.16/15.31 | 4.14/14.53 | 10.7 |
| D_MOM_L21_z0.5 | 268 | 0.7309, 1.39 | 0.5422, 0.93 | 0.7118, 1.37 | 0.5047, 0.91 | 0.4795, 0.86 | 0.5956, 0.96 | 22.1 | 0.4 | 4.42/14.63 | 4.83/17.39 | 10.65 |
| D_MOM_L14_z1.0 | 86 | -0.6346, -0.22 | -0.4144, 0.07 | -0.4655, -0.42 | -0.5172, -0.13 | -0.6518, -0.23 | -0.6518, -0.23 | 19.5 | 0.0 | 4.72/12.72 | 3.49/13.87 | 9.52 |
| D_CSM_mom_L7 | 210 | -1.074, -1.2 | -1.0998, -1.41 | -1.018, -1.79 | -1.0639, -1.34 | -1.0795, -1.37 | -0.9321, -1.16 | 25.5 | 1.0 | 5.65/17.31 | 3.82/15.49 | 12.0 |
| D_CSM_mom_L14 | 177 | 0.1848, 0.53 | -0.556, -0.72 | -0.2372, -0.26 | -0.1304, 0.2 | -0.1071, 0.2 | 0.0646, 0.41 | 25.9 | 1.2 | 5.27/17.02 | 4.4/17.77 | 11.88 |
| D_CSM_mom_L30 | 145 | 0.457, -0.36 | -0.0583, -0.57 | 0.1808, -0.01 | 0.0043, -0.75 | 0.0862, -0.62 | 0.3069, -0.4 | 22.3 | 0.7 | 4.28/15.36 | 5.44/17.08 | 10.93 |

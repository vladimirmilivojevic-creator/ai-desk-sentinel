# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 325 | -0.7921, -1.39 | -1.2433, -2.44 | -0.7876, -1.68 | -1.123, -2.1 | -1.0854, -2.07 | -0.9902, -1.77 | 25.0 | 0.3 | 5.16/15.31 | 4.12/14.53 | 10.7 |
| D_MOM_L21_z0.5 | 270 | 0.7309, 1.39 | 0.5422, 0.93 | 0.7118, 1.37 | 0.5047, 0.91 | 0.4795, 0.86 | 0.5956, 0.96 | 22.1 | 0.4 | 4.42/14.63 | 4.83/17.39 | 10.65 |
| D_MOM_L14_z1.0 | 88 | -0.6346, -0.22 | -0.4144, 0.07 | -0.4655, -0.42 | -0.5172, -0.13 | -0.6518, -0.23 | -0.6518, -0.23 | 19.5 | 0.0 | 4.72/12.72 | 3.49/13.87 | 9.14 |
| D_CSM_mom_L7 | 212 | -1.126, -1.25 | -1.1516, -1.48 | -1.0706, -1.88 | -1.1161, -1.41 | -1.1316, -1.43 | -0.9855, -1.22 | 25.2 | 1.0 | 5.7/17.31 | 3.79/15.49 | 12.0 |
| D_CSM_mom_L14 | 178 | 0.1794, 0.53 | -0.5571, -0.73 | -0.2402, -0.27 | -0.134, 0.19 | -0.1108, 0.19 | 0.0599, 0.41 | 25.7 | 1.2 | 5.26/16.64 | 4.36/17.65 | 11.93 |
| D_CSM_mom_L30 | 145 | 0.441, -0.38 | -0.0707, -0.6 | 0.1667, -0.04 | -0.0086, -0.77 | 0.0728, -0.64 | 0.292, -0.42 | 22.1 | 0.7 | 4.28/15.36 | 5.44/17.08 | 10.93 |

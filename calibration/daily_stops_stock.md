# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 279 | -0.409, -0.64 | -0.9441, -1.59 | -0.5849, -1.05 | -0.6774, -1.16 | -0.6332, -1.14 | -0.5212, -0.88 | 25.4 | 0.4 | 5.16/14.77 | 4.12/15.54 | 10.41 |
| D_MOM_L21_z0.5 | 240 | 0.6762, 1.34 | 0.4656, 0.84 | 0.5704, 1.05 | 0.4964, 1.06 | 0.4678, 0.99 | 0.5995, 1.1 | 22.9 | 0.4 | 4.42/14.55 | 4.5/16.92 | 10.46 |
| D_MOM_L14_z1.0 | 76 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 177 | -0.8989, -1.02 | -0.9564, -1.3 | -0.9395, -1.41 | -0.9549, -1.19 | -0.9737, -1.22 | -0.7958, -0.98 | 23.1 | 1.2 | 5.36/17.26 | 3.64/14.58 | 11.37 |
| D_CSM_mom_L14 | 149 | 0.4786, 0.57 | -0.2592, -0.55 | -0.0612, -0.24 | 0.1744, 0.28 | 0.202, 0.28 | 0.4046, 0.48 | 25.7 | 1.4 | 5.13/15.31 | 4.06/17.77 | 11.42 |
| D_CSM_mom_L30 | 123 | 0.4382, -0.32 | -0.0694, -0.52 | 0.2424, 0.07 | -0.0538, -0.68 | 0.0434, -0.55 | 0.3034, -0.32 | 22.0 | 0.8 | 4.55/15.36 | 5.33/17.44 | 10.67 |

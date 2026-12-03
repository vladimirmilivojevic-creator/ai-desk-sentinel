# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 284 | -0.4322, -0.72 | -0.9791, -1.73 | -0.608, -1.16 | -0.6986, -1.24 | -0.6547, -1.22 | -0.5435, -0.96 | 25.5 | 0.4 | 5.16/14.77 | 4.12/15.54 | 10.44 |
| D_MOM_L21_z0.5 | 241 | 0.5886, 1.16 | 0.394, 0.68 | 0.5129, 0.93 | 0.4132, 0.88 | 0.3854, 0.81 | 0.5138, 0.92 | 22.8 | 0.4 | 4.42/14.63 | 4.52/16.92 | 10.46 |
| D_MOM_L14_z1.0 | 76 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 183 | -0.9103, -1.03 | -1.075, -1.41 | -0.9892, -1.43 | -0.965, -1.19 | -0.9834, -1.22 | -0.8095, -0.99 | 24.3 | 1.2 | 5.45/16.5 | 3.62/14.35 | 11.5 |
| D_CSM_mom_L14 | 152 | 0.4567, 0.54 | -0.2761, -0.59 | -0.0794, -0.28 | 0.1546, 0.25 | 0.182, 0.25 | 0.3832, 0.46 | 25.5 | 1.4 | 5.13/15.31 | 4.06/18.13 | 11.6 |
| D_CSM_mom_L30 | 125 | 0.4217, -0.33 | -0.0817, -0.54 | 0.2275, 0.04 | -0.0662, -0.7 | 0.0302, -0.57 | 0.288, -0.34 | 21.8 | 0.8 | 4.48/15.36 | 5.22/17.44 | 10.67 |

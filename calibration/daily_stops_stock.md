# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 286 | -0.4654, -0.78 | -0.9785, -1.74 | -0.5955, -1.14 | -0.7289, -1.3 | -0.6854, -1.28 | -0.575, -1.01 | 25.7 | 0.4 | 5.16/15.03 | 4.12/15.54 | 10.35 |
| D_MOM_L21_z0.5 | 245 | 0.5886, 1.16 | 0.394, 0.68 | 0.5129, 0.93 | 0.4132, 0.88 | 0.3854, 0.81 | 0.5138, 0.92 | 22.8 | 0.4 | 4.42/14.63 | 4.52/16.92 | 10.49 |
| D_MOM_L14_z1.0 | 76 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 184 | -1.1312, -1.21 | -1.1198, -1.47 | -1.0121, -1.47 | -1.0567, -1.29 | -1.0749, -1.32 | -0.903, -1.07 | 24.6 | 1.1 | 5.45/17.26 | 3.62/14.35 | 11.44 |
| D_CSM_mom_L14 | 152 | 0.3264, 0.46 | -0.3402, -0.65 | -0.119, -0.32 | 0.0302, 0.15 | 0.0572, 0.15 | 0.2557, 0.38 | 25.9 | 1.4 | 5.13/16.06 | 4.06/18.13 | 11.6 |
| D_CSM_mom_L30 | 126 | 0.4369, -0.31 | -0.0623, -0.51 | 0.2444, 0.08 | -0.0469, -0.67 | 0.0487, -0.54 | 0.3043, -0.31 | 21.7 | 0.8 | 4.48/15.36 | 5.33/17.44 | 10.67 |

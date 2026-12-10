# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 296 | -0.604, -1.02 | -1.0991, -2.0 | -0.715, -1.4 | -0.8583, -1.55 | -0.8162, -1.52 | -0.7097, -1.24 | 24.8 | 0.3 | 5.16/14.77 | 4.17/15.42 | 10.68 |
| D_MOM_L21_z0.5 | 248 | 0.7986, 1.5 | 0.6104, 1.06 | 0.7259, 1.34 | 0.629, 1.23 | 0.6021, 1.16 | 0.7263, 1.25 | 22.0 | 0.4 | 4.42/14.55 | 4.74/17.44 | 10.57 |
| D_MOM_L14_z1.0 | 78 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 190 | -0.7807, -0.76 | -0.7698, -0.88 | -0.8854, -1.43 | -0.7098, -0.78 | -0.7271, -0.81 | -0.5637, -0.62 | 23.4 | 1.1 | 5.45/16.5 | 3.82/15.49 | 11.53 |
| D_CSM_mom_L14 | 158 | 0.449, 0.64 | -0.2805, -0.43 | -0.0442, -0.06 | 0.1625, 0.38 | 0.1886, 0.37 | 0.3806, 0.56 | 25.7 | 1.3 | 5.26/16.06 | 4.16/18.13 | 11.7 |
| D_CSM_mom_L30 | 130 | 0.3293, -0.46 | -0.0787, -0.62 | 0.255, -0.0 | -0.1702, -0.87 | -0.0798, -0.74 | 0.1637, -0.5 | 22.2 | 0.8 | 4.55/15.46 | 5.22/17.44 | 10.67 |

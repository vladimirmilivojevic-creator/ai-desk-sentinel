# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 288 | -0.4627, -0.78 | -0.9721, -1.74 | -0.5918, -1.14 | -0.7243, -1.3 | -0.681, -1.28 | -0.5715, -1.01 | 25.5 | 0.4 | 5.13/15.03 | 4.17/15.54 | 10.44 |
| D_MOM_L21_z0.5 | 245 | 0.6312, 1.22 | 0.4382, 0.75 | 0.5562, 1.0 | 0.4574, 0.94 | 0.4297, 0.88 | 0.5571, 0.98 | 22.6 | 0.4 | 4.42/14.63 | 4.63/16.92 | 10.49 |
| D_MOM_L14_z1.0 | 78 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 186 | -1.14, -1.24 | -1.1286, -1.5 | -1.0419, -1.56 | -1.0659, -1.32 | -1.084, -1.35 | -0.9131, -1.1 | 24.4 | 1.1 | 5.46/17.26 | 3.62/14.35 | 11.53 |
| D_CSM_mom_L14 | 152 | 0.3454, 0.47 | -0.3123, -0.63 | -0.0941, -0.29 | 0.0531, 0.17 | 0.0797, 0.17 | 0.2756, 0.4 | 25.5 | 1.3 | 5.12/16.06 | 4.07/18.13 | 11.6 |
| D_CSM_mom_L30 | 126 | 0.4946, -0.27 | 0.0286, -0.43 | 0.3677, 0.21 | -0.0218, -0.65 | 0.0722, -0.52 | 0.3236, -0.3 | 22.1 | 0.8 | 4.55/15.36 | 5.33/17.44 | 10.67 |

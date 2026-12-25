# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 322 | -0.7744, -1.35 | -1.2387, -2.39 | -0.7698, -1.62 | -1.1149, -2.05 | -1.0762, -2.03 | -0.9783, -1.73 | 25.7 | 0.3 | 5.24/15.31 | 4.19/14.53 | 10.78 |
| D_MOM_L21_z0.5 | 262 | 0.8093, 1.48 | 0.629, 1.05 | 0.7858, 1.48 | 0.5795, 1.0 | 0.554, 0.95 | 0.6719, 1.05 | 22.1 | 0.4 | 4.42/14.63 | 4.85/17.44 | 10.57 |
| D_MOM_L14_z1.0 | 82 | -0.679, -0.23 | -0.4504, 0.06 | -0.5034, -0.43 | -0.5572, -0.14 | -0.6969, -0.24 | -0.6969, -0.24 | 20.3 | 0.0 | 4.76/13.52 | 3.46/14.43 | 9.78 |
| D_CSM_mom_L7 | 208 | -1.0249, -1.16 | -1.0365, -1.35 | -0.9734, -1.74 | -1.0147, -1.3 | -1.0306, -1.33 | -0.881, -1.12 | 25.4 | 1.0 | 5.65/17.31 | 3.93/15.49 | 11.99 |
| D_CSM_mom_L14 | 173 | 0.2423, 0.57 | -0.4987, -0.66 | -0.1963, -0.21 | -0.0806, 0.24 | -0.0567, 0.24 | 0.1191, 0.45 | 25.9 | 1.2 | 5.33/17.02 | 4.55/17.77 | 11.88 |
| D_CSM_mom_L30 | 141 | 0.5345, -0.32 | 0.0094, -0.51 | 0.226, 0.04 | 0.0683, -0.69 | 0.1527, -0.57 | 0.38, -0.35 | 22.2 | 0.7 | 4.48/15.36 | 5.5/17.08 | 10.73 |

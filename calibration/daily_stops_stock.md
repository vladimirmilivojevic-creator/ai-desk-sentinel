# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 320 | -0.8338, -1.39 | -1.3042, -2.45 | -0.8291, -1.68 | -1.1787, -2.1 | -1.1395, -2.07 | -1.0403, -1.77 | 26.1 | 0.3 | 5.27/15.35 | 4.14/15.21 | 10.71 |
| D_MOM_L21_z0.5 | 262 | 0.807, 1.47 | 0.6254, 1.04 | 0.7834, 1.46 | 0.5755, 0.99 | 0.5497, 0.94 | 0.6686, 1.03 | 22.3 | 0.4 | 4.42/14.63 | 4.83/17.44 | 10.57 |
| D_MOM_L14_z1.0 | 82 | -0.679, -0.23 | -0.4504, 0.06 | -0.5034, -0.43 | -0.5572, -0.14 | -0.6969, -0.24 | -0.6969, -0.24 | 20.3 | 0.0 | 4.76/13.52 | 3.46/14.43 | 9.78 |
| D_CSM_mom_L7 | 206 | -0.957, -1.09 | -0.9732, -1.27 | -0.9296, -1.66 | -0.9467, -1.23 | -0.9627, -1.26 | -0.8116, -1.05 | 25.1 | 1.0 | 5.64/17.42 | 3.93/15.62 | 11.95 |
| D_CSM_mom_L14 | 171 | 0.2346, 0.56 | -0.5109, -0.68 | -0.2067, -0.23 | -0.0902, 0.23 | -0.0662, 0.22 | 0.1107, 0.43 | 26.1 | 1.2 | 5.33/17.02 | 4.46/17.77 | 11.88 |
| D_CSM_mom_L30 | 140 | 0.5345, -0.32 | 0.0094, -0.51 | 0.226, 0.04 | 0.0683, -0.69 | 0.1527, -0.57 | 0.38, -0.35 | 22.2 | 0.7 | 4.48/15.36 | 5.5/17.08 | 10.7 |

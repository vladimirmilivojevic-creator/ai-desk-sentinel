# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 300 | -0.7174, -1.25 | -1.255, -2.33 | -0.824, -1.67 | -1.0437, -1.93 | -1.0025, -1.9 | -0.8982, -1.6 | 25.7 | 0.3 | 5.33/15.09 | 4.19/15.21 | 10.6 |
| D_MOM_L21_z0.5 | 251 | 0.764, 1.41 | 0.5582, 0.9 | 0.6895, 1.22 | 0.5442, 0.98 | 0.5174, 0.92 | 0.6411, 1.02 | 22.4 | 0.4 | 4.54/14.63 | 4.74/17.44 | 10.49 |
| D_MOM_L14_z1.0 | 78 | -0.6451, -0.16 | -0.4135, 0.13 | -0.4673, -0.36 | -0.5217, -0.08 | -0.6632, -0.18 | -0.6632, -0.18 | 20.5 | 0.0 | 5.12/13.52 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 194 | -0.9399, -0.95 | -0.9536, -1.14 | -1.0033, -1.65 | -0.9204, -1.07 | -0.9374, -1.1 | -0.7766, -0.9 | 24.6 | 1.1 | 5.46/17.31 | 3.71/15.62 | 11.6 |
| D_CSM_mom_L14 | 159 | 0.3889, 0.6 | -0.3444, -0.5 | -0.0852, -0.1 | 0.0409, 0.28 | 0.0666, 0.28 | 0.2561, 0.48 | 26.0 | 1.3 | 5.26/17.02 | 4.24/18.13 | 11.79 |
| D_CSM_mom_L30 | 133 | 0.4505, -0.4 | -0.0601, -0.6 | 0.1356, -0.08 | -0.0373, -0.8 | 0.051, -0.67 | 0.2888, -0.44 | 22.5 | 0.8 | 4.55/15.46 | 5.33/17.44 | 10.73 |

# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 313 | -0.7202, -1.2 | -1.235, -2.3 | -0.7933, -1.59 | -1.0287, -1.86 | -0.989, -1.83 | -0.8885, -1.54 | 25.4 | 0.3 | 5.24/15.09 | 4.17/14.53 | 10.7 |
| D_MOM_L21_z0.5 | 260 | 0.908, 1.75 | 0.7087, 1.28 | 0.8405, 1.64 | 0.6952, 1.33 | 0.6692, 1.27 | 0.789, 1.35 | 21.7 | 0.4 | 4.34/14.55 | 4.85/17.44 | 10.57 |
| D_MOM_L14_z1.0 | 82 | -0.679, -0.23 | -0.4504, 0.06 | -0.5034, -0.43 | -0.5572, -0.14 | -0.6969, -0.24 | -0.6969, -0.24 | 20.3 | 0.0 | 4.76/13.52 | 3.46/14.43 | 9.78 |
| D_CSM_mom_L7 | 201 | -0.8427, -0.87 | -0.8916, -1.08 | -0.8678, -1.48 | -0.8242, -0.99 | -0.8404, -1.02 | -0.6877, -0.82 | 24.9 | 1.0 | 5.56/17.31 | 3.93/15.62 | 11.92 |
| D_CSM_mom_L14 | 168 | 0.3925, 0.63 | -0.3681, -0.58 | -0.0732, -0.13 | 0.0617, 0.31 | 0.0861, 0.31 | 0.2663, 0.51 | 25.9 | 1.2 | 5.27/17.02 | 4.46/17.77 | 11.93 |
| D_CSM_mom_L30 | 139 | 0.5817, -0.26 | 0.0527, -0.43 | 0.2709, 0.14 | 0.112, -0.62 | 0.197, -0.5 | 0.426, -0.28 | 22.4 | 0.7 | 4.48/15.36 | 5.5/17.08 | 10.73 |

# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 317 | -0.7422, -1.24 | -1.2325, -2.31 | -0.7806, -1.57 | -1.0538, -1.91 | -1.0144, -1.89 | -0.9145, -1.59 | 25.6 | 0.3 | 5.24/15.28 | 4.17/15.21 | 10.66 |
| D_MOM_L21_z0.5 | 262 | 0.8456, 1.57 | 0.6579, 1.13 | 0.8049, 1.53 | 0.6131, 1.09 | 0.5872, 1.03 | 0.7066, 1.13 | 22.0 | 0.4 | 4.34/14.63 | 4.83/17.44 | 10.57 |
| D_MOM_L14_z1.0 | 82 | -0.679, -0.23 | -0.4504, 0.06 | -0.5034, -0.43 | -0.5572, -0.14 | -0.6969, -0.24 | -0.6969, -0.24 | 20.3 | 0.0 | 4.76/13.52 | 3.46/14.43 | 9.78 |
| D_CSM_mom_L7 | 204 | -0.9326, -1.03 | -0.9489, -1.21 | -0.905, -1.59 | -0.9222, -1.17 | -0.9383, -1.2 | -0.7864, -1.0 | 25.3 | 1.0 | 5.64/17.42 | 3.93/15.62 | 11.93 |
| D_CSM_mom_L14 | 170 | 0.3925, 0.63 | -0.3681, -0.58 | -0.0732, -0.13 | 0.0617, 0.31 | 0.0861, 0.31 | 0.2663, 0.51 | 25.9 | 1.2 | 5.27/17.02 | 4.46/17.77 | 11.93 |
| D_CSM_mom_L30 | 139 | 0.5817, -0.26 | 0.0527, -0.43 | 0.2709, 0.14 | 0.112, -0.62 | 0.197, -0.5 | 0.426, -0.28 | 22.4 | 0.7 | 4.48/15.36 | 5.5/17.08 | 10.73 |

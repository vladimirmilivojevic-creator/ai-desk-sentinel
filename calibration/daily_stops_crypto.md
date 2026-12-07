# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2884 | 0.1067, -0.45 | 0.0497, -0.66 | 0.1955, -0.3 | 0.1094, -0.8 | 0.0561, -0.94 | 0.0448, -0.98 | 29.2 | 3.6 | 6.93/21.63 | 7.97/24.88 | 12.0 |
| D_MOM_L21_z0.5 | 2544 | 0.8042, 2.33 | 0.2078, 1.15 | 0.1719, 0.64 | 0.498, 1.36 | 0.4858, 1.3 | 0.4441, 1.1 | 31.1 | 4.5 | 7.58/20.52 | 7.77/25.78 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1297 | -0.0244, 0.33 | -0.0127, 0.1 | -0.2636, -0.66 | -0.0295, 0.04 | -0.0274, 0.05 | -0.2242, -0.43 | 34.0 | 5.0 | 8.24/24.58 | 7.93/25.83 | 12.0 |
| D_CSM_mom_L14 | 1074 | 0.5216, 0.52 | 0.3055, 0.47 | 0.3642, 0.92 | 0.5023, 0.67 | 0.4916, 0.66 | 0.3578, 0.41 | 34.3 | 5.0 | 7.86/24.89 | 8.33/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.6206, 1.09 | 0.053, 0.22 | 0.0367, 0.06 | 0.0589, 0.21 | 0.0574, 0.21 | 0.0198, 0.21 | 35.7 | 5.2 | 8.27/25.12 | 8.75/26.87 | 12.0 |

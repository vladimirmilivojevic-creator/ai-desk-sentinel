# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2867 | 0.1232, -0.43 | 0.0619, -0.67 | 0.1985, -0.37 | 0.1314, -0.78 | 0.078, -0.91 | 0.0666, -0.96 | 29.0 | 3.6 | 6.92/21.53 | 7.93/24.81 | 12.0 |
| D_MOM_L21_z0.5 | 2536 | 0.7251, 2.2 | 0.1643, 1.06 | 0.1139, 0.5 | 0.4414, 1.25 | 0.4291, 1.19 | 0.3871, 0.99 | 31.1 | 4.5 | 7.58/20.48 | 7.7/25.61 | 12.0 |
| D_MOM_L14_z1.0 | 735 | 2.5654, 2.75 | 1.0713, 1.23 | -0.0079, -0.47 | 1.457, 1.29 | 1.4587, 1.34 | 1.4947, 1.4 | 34.7 | 8.8 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1295 | 0.0154, 0.42 | 0.0292, 0.18 | -0.2498, -0.64 | 0.0245, 0.15 | 0.0266, 0.15 | -0.1706, -0.33 | 33.6 | 5.0 | 8.19/24.24 | 7.92/25.78 | 12.0 |
| D_CSM_mom_L14 | 1070 | 0.53, 0.53 | 0.301, 0.45 | 0.3552, 0.85 | 0.545, 0.74 | 0.5318, 0.73 | 0.3974, 0.47 | 34.4 | 5.0 | 7.86/24.48 | 8.22/28.22 | 12.0 |
| D_CSM_mom_L30 | 918 | 0.5868, 1.02 | 0.036, 0.22 | -0.0088, -0.06 | 0.076, 0.27 | 0.0744, 0.26 | 0.0368, 0.26 | 35.7 | 5.1 | 8.17/24.88 | 8.52/26.83 | 12.0 |

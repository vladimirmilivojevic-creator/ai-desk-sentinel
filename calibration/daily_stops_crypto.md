# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2882 | 0.1061, -0.45 | 0.0517, -0.66 | 0.1985, -0.29 | 0.1088, -0.81 | 0.0554, -0.94 | 0.044, -0.98 | 29.3 | 3.6 | 6.93/21.63 | 7.99/24.88 | 12.0 |
| D_MOM_L21_z0.5 | 2546 | 0.868, 2.42 | 0.2724, 1.27 | 0.2435, 0.8 | 0.5626, 1.46 | 0.5504, 1.39 | 0.5088, 1.2 | 31.1 | 4.5 | 7.57/20.48 | 7.81/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1296 | -0.015, 0.36 | 0.0063, 0.16 | -0.2449, -0.57 | -0.0201, 0.07 | -0.018, 0.07 | -0.2148, -0.41 | 34.2 | 5.1 | 8.32/24.58 | 7.95/25.83 | 12.0 |
| D_CSM_mom_L14 | 1074 | 0.4489, 0.43 | 0.2662, 0.4 | 0.3375, 0.84 | 0.4526, 0.61 | 0.4394, 0.59 | 0.3062, 0.34 | 34.9 | 5.0 | 7.87/25.33 | 8.29/28.34 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.6143, 1.08 | -0.0079, 0.1 | -0.0093, -0.06 | 0.0481, 0.2 | 0.0508, 0.2 | 0.0132, 0.2 | 36.0 | 5.1 | 8.28/25.12 | 8.7/26.83 | 12.0 |

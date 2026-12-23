# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2897 | 0.032, -0.58 | -0.0208, -0.81 | 0.1301, -0.48 | 0.0398, -0.93 | -0.0128, -1.07 | -0.024, -1.11 | 29.3 | 3.5 | 6.95/21.64 | 8.0/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2573 | 0.8201, 2.43 | 0.2359, 1.32 | 0.2129, 0.87 | 0.5238, 1.49 | 0.5118, 1.42 | 0.4706, 1.23 | 31.0 | 4.5 | 7.58/20.48 | 7.8/25.92 | 12.0 |
| D_MOM_L14_z1.0 | 737 | 2.5476, 2.7 | 1.0494, 1.17 | -0.0281, -0.52 | 1.4362, 1.24 | 1.4378, 1.29 | 1.474, 1.36 | 34.8 | 8.9 | 8.36/21.98 | 9.27/33.89 | 12.0 |
| D_CSM_mom_L7 | 1304 | -0.0764, 0.24 | -0.0493, 0.06 | -0.2838, -0.7 | -0.0676, -0.02 | -0.0635, -0.01 | -0.2593, -0.49 | 34.4 | 5.1 | 8.34/24.58 | 7.94/25.78 | 12.0 |
| D_CSM_mom_L14 | 1082 | 0.3663, 0.32 | 0.1653, 0.25 | 0.2396, 0.61 | 0.3588, 0.44 | 0.3501, 0.43 | 0.2172, 0.18 | 35.2 | 5.0 | 8.0/25.57 | 8.29/28.34 | 12.0 |
| D_CSM_mom_L30 | 923 | 0.4716, 0.83 | -0.1008, -0.14 | -0.0907, -0.33 | -0.0748, -0.05 | -0.0721, -0.06 | -0.1096, -0.04 | 36.5 | 5.1 | 8.39/25.63 | 8.7/26.83 | 12.0 |

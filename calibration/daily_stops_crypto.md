# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2898 | 0.0459, -0.5 | -0.0129, -0.76 | 0.1417, -0.41 | 0.0538, -0.85 | 0.0012, -0.98 | -0.0101, -1.03 | 29.3 | 3.5 | 6.95/21.64 | 7.99/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2571 | 0.8342, 2.4 | 0.2611, 1.32 | 0.2368, 0.83 | 0.5449, 1.47 | 0.5328, 1.4 | 0.4916, 1.21 | 30.9 | 4.5 | 7.55/20.48 | 7.82/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 738 | 2.5622, 2.76 | 1.064, 1.22 | -0.009, -0.45 | 1.4508, 1.3 | 1.4525, 1.35 | 1.4886, 1.41 | 34.8 | 8.9 | 8.34/21.98 | 9.27/33.89 | 12.0 |
| D_CSM_mom_L7 | 1302 | -0.0796, 0.22 | -0.052, 0.04 | -0.2925, -0.75 | -0.0708, -0.04 | -0.0667, -0.03 | -0.2626, -0.51 | 34.4 | 5.1 | 8.34/24.58 | 7.99/25.78 | 12.0 |
| D_CSM_mom_L14 | 1081 | 0.3673, 0.31 | 0.1852, 0.27 | 0.2497, 0.62 | 0.3598, 0.44 | 0.3511, 0.43 | 0.2178, 0.18 | 35.1 | 5.0 | 7.94/25.57 | 8.3/28.34 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4825, 0.83 | -0.0881, -0.09 | -0.0816, -0.3 | -0.0539, -0.02 | -0.0512, -0.02 | -0.0887, -0.01 | 36.4 | 5.1 | 8.39/25.58 | 8.7/26.83 | 12.0 |

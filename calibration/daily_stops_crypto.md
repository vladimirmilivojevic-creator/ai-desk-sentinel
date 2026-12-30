# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2894 | 0.0419, -0.55 | -0.0359, -0.82 | 0.12, -0.48 | 0.0497, -0.91 | -0.0027, -1.04 | -0.014, -1.09 | 29.4 | 3.5 | 6.99/21.63 | 7.99/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2579 | 0.8236, 2.44 | 0.2362, 1.29 | 0.1914, 0.76 | 0.5277, 1.5 | 0.5157, 1.43 | 0.4746, 1.24 | 31.0 | 4.5 | 7.62/20.48 | 7.76/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 735 | 2.6114, 2.83 | 1.0884, 1.27 | -0.0067, -0.44 | 1.5004, 1.38 | 1.5021, 1.43 | 1.5383, 1.48 | 34.7 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1306 | -0.0356, 0.38 | -0.024, 0.17 | -0.2552, -0.54 | -0.0275, 0.11 | -0.0234, 0.12 | -0.2192, -0.35 | 34.4 | 5.1 | 8.34/24.58 | 7.99/25.78 | 12.0 |
| D_CSM_mom_L14 | 1086 | 0.4093, 0.44 | 0.2137, 0.41 | 0.2425, 0.66 | 0.4009, 0.57 | 0.3923, 0.56 | 0.2599, 0.31 | 35.0 | 5.0 | 8.01/25.57 | 8.45/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.5453, 0.95 | -0.0612, -0.05 | -0.0496, -0.21 | 0.0017, 0.09 | 0.0044, 0.09 | -0.0332, 0.1 | 36.5 | 5.1 | 8.39/25.58 | 8.75/26.83 | 12.0 |

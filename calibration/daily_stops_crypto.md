# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2904 | 0.0448, -0.61 | -0.038, -1.01 | 0.1167, -0.65 | 0.0526, -0.97 | 0.0003, -1.1 | -0.011, -1.15 | 29.4 | 3.5 | 7.0/21.63 | 7.95/24.6 | 12.0 |
| D_MOM_L21_z0.5 | 2576 | 0.863, 2.5 | 0.2642, 1.32 | 0.2082, 0.79 | 0.5643, 1.56 | 0.5522, 1.5 | 0.5112, 1.3 | 30.8 | 4.5 | 7.62/20.37 | 7.77/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 738 | 2.5806, 2.8 | 1.0597, 1.23 | -0.0313, -0.49 | 1.4726, 1.35 | 1.4743, 1.4 | 1.5104, 1.45 | 34.7 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1304 | 0.0085, 0.46 | 0.0049, 0.22 | -0.2047, -0.39 | 0.0148, 0.18 | 0.0189, 0.19 | -0.1767, -0.28 | 34.3 | 5.1 | 8.24/24.58 | 8.03/25.83 | 12.0 |
| D_CSM_mom_L14 | 1088 | 0.3679, 0.39 | 0.1771, 0.34 | 0.2067, 0.58 | 0.3514, 0.5 | 0.3428, 0.49 | 0.2107, 0.24 | 34.9 | 5.0 | 8.04/25.57 | 8.38/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.5202, 0.91 | -0.0767, -0.09 | -0.07, -0.27 | -0.0285, 0.04 | -0.0258, 0.03 | -0.0633, 0.05 | 36.5 | 5.1 | 8.41/25.63 | 8.75/26.83 | 12.0 |

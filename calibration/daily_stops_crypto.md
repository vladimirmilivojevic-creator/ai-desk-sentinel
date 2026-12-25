# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2904 | -0.0201, -0.58 | -0.0773, -0.87 | 0.088, -0.53 | -0.0103, -0.94 | -0.065, -1.07 | -0.0762, -1.12 | 29.6 | 3.5 | 7.04/21.64 | 7.93/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2573 | 0.8368, 2.35 | 0.2421, 1.2 | 0.2092, 0.69 | 0.5312, 1.39 | 0.5191, 1.33 | 0.4779, 1.14 | 31.0 | 4.5 | 7.62/20.48 | 7.78/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 737 | 2.4913, 2.66 | 1.0155, 1.14 | -0.0478, -0.54 | 1.3805, 1.2 | 1.3821, 1.25 | 1.4183, 1.32 | 35.1 | 8.9 | 8.37/22.19 | 9.25/33.89 | 12.0 |
| D_CSM_mom_L7 | 1302 | -0.0641, 0.27 | -0.0268, 0.08 | -0.27, -0.69 | -0.056, -0.0 | -0.0519, 0.01 | -0.248, -0.47 | 34.4 | 5.1 | 8.35/24.58 | 7.97/25.78 | 12.0 |
| D_CSM_mom_L14 | 1082 | 0.3878, 0.36 | 0.1962, 0.3 | 0.2559, 0.66 | 0.3802, 0.48 | 0.3716, 0.48 | 0.2388, 0.22 | 35.2 | 5.0 | 7.94/25.57 | 8.33/28.34 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.5098, 0.9 | -0.0573, -0.05 | -0.0502, -0.23 | -0.0378, 0.02 | -0.0351, 0.02 | -0.0727, 0.04 | 36.5 | 5.1 | 8.39/25.63 | 8.75/26.83 | 12.0 |

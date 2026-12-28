# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2894 | 0.0406, -0.54 | -0.0346, -0.84 | 0.1216, -0.49 | 0.0485, -0.89 | -0.0041, -1.03 | -0.0153, -1.07 | 29.4 | 3.5 | 7.01/21.63 | 7.99/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2580 | 0.8261, 2.38 | 0.2271, 1.19 | 0.2021, 0.7 | 0.5292, 1.43 | 0.5171, 1.37 | 0.4759, 1.17 | 31.1 | 4.5 | 7.62/20.41 | 7.77/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 740 | 2.5225, 2.75 | 1.0187, 1.19 | -0.0472, -0.51 | 1.4164, 1.29 | 1.418, 1.34 | 1.4539, 1.4 | 35.0 | 8.8 | 8.36/22.07 | 9.25/33.89 | 12.0 |
| D_CSM_mom_L7 | 1305 | -0.0399, 0.37 | -0.0237, 0.17 | -0.2599, -0.55 | -0.0318, 0.1 | -0.0277, 0.11 | -0.2235, -0.37 | 34.4 | 5.1 | 8.34/24.58 | 8.03/25.78 | 12.0 |
| D_CSM_mom_L14 | 1083 | 0.3924, 0.4 | 0.1959, 0.34 | 0.2578, 0.7 | 0.3834, 0.52 | 0.374, 0.51 | 0.2415, 0.26 | 35.1 | 5.0 | 7.94/25.57 | 8.39/28.34 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.548, 0.94 | -0.0449, -0.02 | -0.0372, -0.2 | 0.0044, 0.08 | 0.0071, 0.08 | -0.0304, 0.09 | 36.4 | 5.1 | 8.37/25.58 | 8.76/26.83 | 12.0 |

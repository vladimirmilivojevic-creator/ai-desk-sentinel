# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2890 | 0.0631, -0.54 | 0.0212, -0.71 | 0.1676, -0.33 | 0.0705, -0.9 | 0.018, -1.03 | 0.0067, -1.07 | 29.3 | 3.6 | 6.95/21.64 | 8.01/24.73 | 12.0 |
| D_MOM_L21_z0.5 | 2563 | 0.8916, 2.43 | 0.2937, 1.27 | 0.283, 0.87 | 0.5883, 1.47 | 0.5762, 1.41 | 0.5349, 1.21 | 30.9 | 4.5 | 7.55/20.41 | 7.82/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 733 | 2.5691, 2.74 | 1.0708, 1.22 | -0.0022, -0.44 | 1.4576, 1.28 | 1.4593, 1.33 | 1.4954, 1.39 | 34.8 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1301 | -0.1182, 0.14 | -0.0545, 0.01 | -0.2827, -0.69 | -0.1042, -0.11 | -0.1022, -0.11 | -0.2987, -0.59 | 34.5 | 5.1 | 8.35/24.59 | 7.92/25.83 | 12.0 |
| D_CSM_mom_L14 | 1076 | 0.3901, 0.38 | 0.2148, 0.34 | 0.2899, 0.78 | 0.3958, 0.53 | 0.3889, 0.53 | 0.2555, 0.28 | 35.1 | 5.0 | 7.92/25.57 | 8.29/28.47 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.4824, 0.85 | -0.075, -0.04 | -0.0677, -0.21 | -0.054, -0.0 | -0.0513, -0.0 | -0.0888, 0.01 | 36.3 | 5.1 | 8.37/25.58 | 8.67/26.83 | 12.0 |

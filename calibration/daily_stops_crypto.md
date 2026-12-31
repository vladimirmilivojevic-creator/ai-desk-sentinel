# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2896 | 0.0433, -0.55 | -0.0344, -0.82 | 0.1205, -0.48 | 0.0511, -0.91 | -0.0013, -1.04 | -0.0125, -1.08 | 29.4 | 3.5 | 6.96/21.63 | 7.97/24.6 | 12.0 |
| D_MOM_L21_z0.5 | 2578 | 0.8405, 2.48 | 0.2493, 1.35 | 0.2048, 0.82 | 0.5441, 1.54 | 0.532, 1.47 | 0.491, 1.28 | 30.9 | 4.5 | 7.6/20.42 | 7.76/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 736 | 2.6114, 2.83 | 1.0884, 1.27 | -0.0067, -0.44 | 1.5004, 1.38 | 1.5021, 1.43 | 1.5383, 1.48 | 34.7 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1305 | -0.0304, 0.44 | -0.0146, 0.21 | -0.2488, -0.51 | -0.0223, 0.16 | -0.0182, 0.17 | -0.214, -0.3 | 34.3 | 5.1 | 8.32/24.58 | 7.97/25.78 | 12.0 |
| D_CSM_mom_L14 | 1086 | 0.4126, 0.45 | 0.2165, 0.39 | 0.2427, 0.63 | 0.4042, 0.57 | 0.3956, 0.57 | 0.2632, 0.32 | 35.0 | 5.0 | 8.01/25.57 | 8.45/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.542, 0.94 | -0.065, -0.06 | -0.0526, -0.23 | -0.0016, 0.08 | 0.0011, 0.07 | -0.0364, 0.09 | 36.5 | 5.1 | 8.39/25.58 | 8.76/26.83 | 12.0 |

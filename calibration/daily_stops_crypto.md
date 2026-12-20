# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2901 | 0.0529, -0.53 | -0.0043, -0.81 | 0.1591, -0.45 | 0.0607, -0.89 | 0.0081, -1.02 | -0.0031, -1.07 | 29.5 | 3.5 | 7.0/21.64 | 7.99/24.73 | 12.0 |
| D_MOM_L21_z0.5 | 2568 | 0.8733, 2.41 | 0.2823, 1.27 | 0.2804, 0.88 | 0.5771, 1.46 | 0.5649, 1.4 | 0.5236, 1.2 | 31.0 | 4.5 | 7.55/20.38 | 7.83/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 736 | 2.5726, 2.78 | 1.0744, 1.26 | 0.0014, -0.4 | 1.4612, 1.32 | 1.4628, 1.37 | 1.499, 1.43 | 34.8 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1300 | -0.0823, 0.21 | -0.0503, 0.02 | -0.2798, -0.73 | -0.0735, -0.06 | -0.0694, -0.05 | -0.2655, -0.53 | 34.4 | 5.1 | 8.35/24.58 | 7.95/25.83 | 12.0 |
| D_CSM_mom_L14 | 1081 | 0.3888, 0.37 | 0.2078, 0.32 | 0.279, 0.68 | 0.3811, 0.5 | 0.3702, 0.49 | 0.237, 0.24 | 34.9 | 5.0 | 7.92/25.33 | 8.3/28.34 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4562, 0.82 | -0.1012, -0.09 | -0.0773, -0.28 | -0.0832, -0.03 | -0.0821, -0.04 | -0.1195, -0.02 | 36.5 | 5.1 | 8.39/25.58 | 8.7/26.83 | 12.0 |

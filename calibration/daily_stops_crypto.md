# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2890 | 0.0776, -0.49 | 0.0278, -0.7 | 0.1669, -0.33 | 0.086, -0.84 | 0.0329, -0.97 | 0.0216, -1.02 | 29.3 | 3.6 | 6.95/21.64 | 8.0/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2557 | 0.8823, 2.43 | 0.2891, 1.29 | 0.2822, 0.89 | 0.5777, 1.47 | 0.5655, 1.41 | 0.524, 1.22 | 31.1 | 4.5 | 7.55/20.42 | 7.82/26.04 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5615, 2.73 | 1.0554, 1.17 | -0.0107, -0.48 | 1.4516, 1.27 | 1.4532, 1.32 | 1.4893, 1.38 | 34.9 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1301 | -0.1003, 0.16 | -0.025, 0.09 | -0.2583, -0.64 | -0.0801, -0.07 | -0.0805, -0.07 | -0.2771, -0.56 | 34.4 | 5.1 | 8.35/24.59 | 7.94/25.83 | 12.0 |
| D_CSM_mom_L14 | 1074 | 0.4025, 0.34 | 0.2546, 0.37 | 0.3265, 0.8 | 0.4128, 0.52 | 0.4021, 0.51 | 0.2685, 0.25 | 34.9 | 5.1 | 7.92/25.57 | 8.29/28.47 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4702, 0.85 | -0.08, -0.02 | -0.0625, -0.21 | -0.0698, -0.0 | -0.0687, -0.01 | -0.1061, 0.01 | 36.4 | 5.1 | 8.39/25.58 | 8.67/26.83 | 12.0 |

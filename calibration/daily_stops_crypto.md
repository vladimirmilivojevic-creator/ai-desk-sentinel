# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2902 | 0.0182, -0.58 | -0.047, -0.83 | 0.1111, -0.49 | 0.026, -0.93 | -0.0265, -1.07 | -0.0377, -1.11 | 29.4 | 3.5 | 6.99/21.63 | 7.99/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2576 | 0.8221, 2.42 | 0.2344, 1.32 | 0.2162, 0.88 | 0.5253, 1.48 | 0.5133, 1.42 | 0.4721, 1.22 | 30.9 | 4.5 | 7.58/20.42 | 7.79/25.92 | 12.0 |
| D_MOM_L14_z1.0 | 737 | 2.496, 2.62 | 1.0202, 1.12 | -0.0431, -0.56 | 1.3852, 1.17 | 1.3868, 1.22 | 1.423, 1.29 | 35.1 | 8.9 | 8.37/22.19 | 9.25/33.89 | 12.0 |
| D_CSM_mom_L7 | 1303 | -0.0709, 0.3 | -0.0403, 0.09 | -0.2761, -0.67 | -0.0622, 0.03 | -0.058, 0.04 | -0.254, -0.44 | 34.3 | 5.1 | 8.34/24.58 | 7.95/25.78 | 12.0 |
| D_CSM_mom_L14 | 1082 | 0.3674, 0.33 | 0.1693, 0.27 | 0.2421, 0.63 | 0.3598, 0.45 | 0.3512, 0.45 | 0.2183, 0.19 | 35.2 | 5.0 | 8.0/25.57 | 8.33/28.34 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4819, 0.86 | -0.0922, -0.11 | -0.0859, -0.3 | -0.0651, -0.02 | -0.0624, -0.03 | -0.0999, -0.01 | 36.5 | 5.1 | 8.39/25.63 | 8.7/26.83 | 12.0 |

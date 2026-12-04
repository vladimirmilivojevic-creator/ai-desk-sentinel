# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2867 | 0.1108, -0.41 | 0.05, -0.64 | 0.1947, -0.27 | 0.1166, -0.76 | 0.0633, -0.89 | 0.0519, -0.94 | 29.1 | 3.6 | 6.92/21.53 | 7.93/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2548 | 0.7276, 2.23 | 0.1469, 1.07 | 0.0932, 0.51 | 0.421, 1.26 | 0.4087, 1.2 | 0.367, 1.0 | 31.1 | 4.5 | 7.6/20.52 | 7.69/25.56 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1294 | 0.0038, 0.37 | 0.0157, 0.13 | -0.2534, -0.67 | 0.0129, 0.1 | 0.015, 0.1 | -0.1822, -0.38 | 33.8 | 5.0 | 8.22/24.24 | 7.94/25.78 | 12.0 |
| D_CSM_mom_L14 | 1074 | 0.5184, 0.52 | 0.2893, 0.45 | 0.3507, 0.86 | 0.5099, 0.72 | 0.4967, 0.7 | 0.3628, 0.44 | 34.3 | 5.0 | 7.86/24.88 | 8.29/28.22 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.6125, 1.07 | 0.0389, 0.2 | 0.0351, 0.01 | 0.0665, 0.24 | 0.0676, 0.24 | 0.0301, 0.24 | 35.7 | 5.1 | 8.25/24.95 | 8.67/26.83 | 12.0 |

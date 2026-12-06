# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2885 | 0.1119, -0.44 | 0.0536, -0.66 | 0.1982, -0.3 | 0.1175, -0.8 | 0.0641, -0.93 | 0.0528, -0.97 | 29.1 | 3.6 | 6.92/21.53 | 7.93/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2550 | 0.7617, 2.28 | 0.1657, 1.1 | 0.121, 0.56 | 0.4557, 1.31 | 0.4435, 1.24 | 0.4018, 1.05 | 31.1 | 4.5 | 7.6/20.52 | 7.72/25.64 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1297 | -0.0376, 0.28 | -0.0259, 0.03 | -0.28, -0.75 | -0.0426, -0.01 | -0.0405, -0.01 | -0.2374, -0.49 | 34.0 | 5.0 | 8.24/24.58 | 7.92/25.78 | 12.0 |
| D_CSM_mom_L14 | 1075 | 0.5405, 0.53 | 0.3097, 0.46 | 0.369, 0.88 | 0.5138, 0.67 | 0.5031, 0.66 | 0.3694, 0.4 | 34.3 | 5.0 | 7.86/24.89 | 8.29/28.34 | 12.0 |
| D_CSM_mom_L30 | 920 | 0.5974, 1.06 | 0.0097, 0.17 | 0.01, -0.04 | 0.0283, 0.17 | 0.0294, 0.17 | -0.0081, 0.18 | 35.9 | 5.1 | 8.28/25.12 | 8.7/26.83 | 12.0 |

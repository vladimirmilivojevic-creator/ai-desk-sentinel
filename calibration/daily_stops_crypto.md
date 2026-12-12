# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2888 | 0.0816, -0.48 | 0.0291, -0.69 | 0.17, -0.32 | 0.0898, -0.83 | 0.0369, -0.96 | 0.0256, -1.01 | 29.3 | 3.6 | 6.95/21.64 | 8.01/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2557 | 0.8872, 2.46 | 0.292, 1.31 | 0.289, 0.94 | 0.5824, 1.5 | 0.5703, 1.44 | 0.5288, 1.25 | 31.1 | 4.5 | 7.55/20.48 | 7.84/26.08 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5615, 2.73 | 1.0554, 1.17 | -0.0107, -0.48 | 1.4516, 1.27 | 1.4532, 1.32 | 1.4893, 1.38 | 34.9 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1297 | -0.0957, 0.2 | -0.0238, 0.12 | -0.2505, -0.57 | -0.0755, -0.03 | -0.0759, -0.04 | -0.2726, -0.52 | 34.5 | 5.1 | 8.35/24.59 | 7.97/25.83 | 12.0 |
| D_CSM_mom_L14 | 1076 | 0.4123, 0.43 | 0.2515, 0.45 | 0.3393, 0.91 | 0.4214, 0.61 | 0.4083, 0.59 | 0.2749, 0.34 | 35.0 | 5.0 | 7.91/25.57 | 8.3/28.47 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.5219, 0.9 | -0.0587, -0.0 | -0.0319, -0.13 | -0.0351, 0.03 | -0.0286, 0.03 | -0.0661, 0.05 | 36.3 | 5.1 | 8.36/25.44 | 8.67/26.83 | 12.0 |

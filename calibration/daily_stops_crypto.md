# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2895 | 0.0613, -0.55 | 0.0046, -0.87 | 0.1646, -0.44 | 0.0691, -0.9 | 0.0166, -1.04 | 0.0053, -1.08 | 29.4 | 3.5 | 6.99/21.64 | 7.99/24.73 | 12.0 |
| D_MOM_L21_z0.5 | 2569 | 0.8836, 2.43 | 0.29, 1.28 | 0.2774, 0.85 | 0.5803, 1.46 | 0.5682, 1.4 | 0.5269, 1.2 | 31.0 | 4.5 | 7.55/20.41 | 7.82/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5751, 2.75 | 1.0768, 1.23 | -0.0044, -0.45 | 1.4637, 1.3 | 1.4653, 1.35 | 1.5014, 1.41 | 34.8 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1300 | -0.0815, 0.23 | -0.0512, 0.04 | -0.2778, -0.68 | -0.0727, -0.04 | -0.0686, -0.03 | -0.2645, -0.51 | 34.5 | 5.1 | 8.36/24.58 | 7.97/25.83 | 12.0 |
| D_CSM_mom_L14 | 1081 | 0.3974, 0.41 | 0.2112, 0.37 | 0.2892, 0.75 | 0.3902, 0.54 | 0.3802, 0.54 | 0.2469, 0.28 | 35.1 | 5.0 | 7.92/25.33 | 8.3/28.34 | 12.0 |
| D_CSM_mom_L30 | 923 | 0.4712, 0.84 | -0.0793, -0.04 | -0.0601, -0.19 | -0.0678, -0.01 | -0.0613, -0.01 | -0.0988, 0.01 | 36.3 | 5.1 | 8.39/25.58 | 8.7/26.83 | 12.0 |

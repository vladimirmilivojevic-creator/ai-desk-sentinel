# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2897 | 0.038, -0.55 | -0.0204, -0.82 | 0.1342, -0.48 | 0.0459, -0.9 | -0.0067, -1.04 | -0.018, -1.08 | 29.3 | 3.5 | 6.95/21.64 | 7.99/24.62 | 12.0 |
| D_MOM_L21_z0.5 | 2568 | 0.855, 2.42 | 0.2644, 1.27 | 0.2492, 0.84 | 0.559, 1.47 | 0.5469, 1.41 | 0.5056, 1.22 | 31.0 | 4.5 | 7.53/20.38 | 7.82/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 738 | 2.5655, 2.73 | 1.0673, 1.21 | -0.0057, -0.46 | 1.4541, 1.28 | 1.4557, 1.33 | 1.4919, 1.39 | 34.8 | 8.9 | 8.34/21.98 | 9.27/33.89 | 12.0 |
| D_CSM_mom_L7 | 1301 | -0.0837, 0.2 | -0.0518, 0.02 | -0.297, -0.78 | -0.0749, -0.07 | -0.0708, -0.05 | -0.2669, -0.54 | 34.4 | 5.1 | 8.35/24.58 | 7.97/25.78 | 12.0 |
| D_CSM_mom_L14 | 1081 | 0.385, 0.34 | 0.2067, 0.29 | 0.2583, 0.63 | 0.3799, 0.47 | 0.3704, 0.46 | 0.2372, 0.21 | 34.8 | 5.0 | 7.92/25.34 | 8.3/28.34 | 12.0 |
| D_CSM_mom_L30 | 922 | 0.4795, 0.84 | -0.0845, -0.07 | -0.084, -0.27 | -0.0563, -0.01 | -0.0536, -0.01 | -0.0911, 0.01 | 36.3 | 5.1 | 8.39/25.58 | 8.75/26.83 | 12.0 |

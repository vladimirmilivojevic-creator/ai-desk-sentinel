# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2898 | 0.0355, -0.58 | -0.0423, -0.85 | 0.112, -0.53 | 0.0433, -0.94 | -0.0091, -1.07 | -0.0203, -1.12 | 29.4 | 3.5 | 7.0/21.63 | 7.95/24.6 | 12.0 |
| D_MOM_L21_z0.5 | 2577 | 0.8899, 2.51 | 0.2823, 1.32 | 0.2272, 0.78 | 0.5858, 1.56 | 0.5737, 1.5 | 0.5326, 1.31 | 30.8 | 4.5 | 7.6/20.38 | 7.78/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 738 | 2.6114, 2.83 | 1.0884, 1.27 | -0.0067, -0.44 | 1.5004, 1.38 | 1.5021, 1.43 | 1.5383, 1.48 | 34.7 | 8.9 | 8.36/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1304 | -0.0129, 0.43 | -0.0165, 0.2 | -0.2303, -0.43 | -0.0066, 0.16 | -0.0025, 0.17 | -0.1984, -0.31 | 34.3 | 5.1 | 8.32/24.58 | 8.03/25.78 | 12.0 |
| D_CSM_mom_L14 | 1087 | 0.3912, 0.4 | 0.2003, 0.34 | 0.2255, 0.6 | 0.3747, 0.52 | 0.3661, 0.51 | 0.2339, 0.26 | 34.9 | 5.0 | 8.02/25.57 | 8.39/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.5278, 0.92 | -0.0782, -0.09 | -0.068, -0.27 | -0.0152, 0.05 | -0.0125, 0.05 | -0.05, 0.06 | 36.4 | 5.1 | 8.39/25.58 | 8.7/26.83 | 12.0 |

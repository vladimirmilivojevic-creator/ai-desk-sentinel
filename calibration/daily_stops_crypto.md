# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2906 | 0.0144, -0.6 | -0.0655, -0.99 | 0.0822, -0.67 | 0.0221, -0.96 | -0.0302, -1.09 | -0.0414, -1.13 | 29.7 | 3.5 | 7.04/21.63 | 7.93/24.52 | 12.0 |
| D_MOM_L21_z0.5 | 2578 | 0.8291, 2.36 | 0.228, 1.16 | 0.2082, 0.69 | 0.5348, 1.41 | 0.5227, 1.35 | 0.4815, 1.16 | 31.2 | 4.5 | 7.62/20.38 | 7.81/25.97 | 12.0 |
| D_MOM_L14_z1.0 | 739 | 2.5093, 2.71 | 1.0112, 1.14 | -0.0547, -0.55 | 1.4031, 1.25 | 1.4048, 1.3 | 1.4407, 1.36 | 35.0 | 8.8 | 8.36/22.07 | 9.25/33.89 | 12.0 |
| D_CSM_mom_L7 | 1306 | -0.0568, 0.29 | -0.0356, 0.09 | -0.2729, -0.64 | -0.0487, 0.02 | -0.0446, 0.03 | -0.2402, -0.45 | 34.4 | 5.1 | 8.35/24.58 | 8.03/25.78 | 12.0 |
| D_CSM_mom_L14 | 1083 | 0.3683, 0.36 | 0.1775, 0.29 | 0.2342, 0.63 | 0.3593, 0.48 | 0.3499, 0.47 | 0.2173, 0.22 | 35.1 | 5.0 | 8.0/25.57 | 8.39/28.34 | 12.0 |
| D_CSM_mom_L30 | 919 | 0.5324, 0.93 | -0.0523, -0.03 | -0.045, -0.21 | -0.0163, 0.06 | -0.0136, 0.06 | -0.0511, 0.07 | 36.5 | 5.1 | 8.39/25.63 | 8.82/26.83 | 12.0 |

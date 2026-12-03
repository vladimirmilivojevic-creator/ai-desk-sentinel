# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2867 | 0.1108, -0.41 | 0.05, -0.64 | 0.1947, -0.27 | 0.1166, -0.76 | 0.0633, -0.89 | 0.0519, -0.94 | 29.1 | 3.6 | 6.92/21.53 | 7.93/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2545 | 0.7253, 2.21 | 0.1444, 1.05 | 0.0906, 0.49 | 0.4185, 1.24 | 0.4063, 1.18 | 0.3645, 0.98 | 31.1 | 4.5 | 7.62/20.52 | 7.69/25.56 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1296 | 0.0094, 0.46 | 0.0224, 0.18 | -0.2498, -0.6 | 0.0185, 0.18 | 0.0206, 0.19 | -0.1765, -0.29 | 33.7 | 5.0 | 8.19/24.24 | 7.92/25.78 | 12.0 |
| D_CSM_mom_L14 | 1075 | 0.5165, 0.52 | 0.285, 0.46 | 0.3339, 0.84 | 0.508, 0.71 | 0.4947, 0.69 | 0.3607, 0.44 | 34.4 | 5.0 | 7.86/24.88 | 8.17/28.22 | 12.0 |
| D_CSM_mom_L30 | 919 | 0.606, 1.08 | 0.0278, 0.23 | -0.0208, -0.05 | 0.0585, 0.25 | 0.0662, 0.26 | 0.0287, 0.26 | 35.7 | 5.1 | 8.27/24.95 | 8.61/26.83 | 12.0 |

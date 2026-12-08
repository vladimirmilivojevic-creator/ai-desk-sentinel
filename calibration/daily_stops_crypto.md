# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2887 | 0.1067, -0.45 | 0.0497, -0.66 | 0.1955, -0.3 | 0.1094, -0.8 | 0.0561, -0.94 | 0.0448, -0.98 | 29.2 | 3.6 | 6.93/21.63 | 7.97/24.88 | 12.0 |
| D_MOM_L21_z0.5 | 2545 | 0.8238, 2.37 | 0.234, 1.22 | 0.2021, 0.74 | 0.5177, 1.4 | 0.5054, 1.34 | 0.4638, 1.15 | 31.1 | 4.5 | 7.58/20.52 | 7.78/25.88 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1296 | -0.0103, 0.39 | 0.014, 0.21 | -0.2435, -0.54 | -0.0153, 0.1 | -0.0132, 0.1 | -0.2101, -0.37 | 34.0 | 5.1 | 8.28/24.58 | 7.95/25.83 | 12.0 |
| D_CSM_mom_L14 | 1074 | 0.4745, 0.47 | 0.2498, 0.39 | 0.3372, 0.85 | 0.452, 0.62 | 0.4388, 0.6 | 0.3052, 0.35 | 34.8 | 5.0 | 7.89/25.33 | 8.3/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.6162, 1.08 | 0.0364, 0.19 | 0.0206, -0.0 | 0.0517, 0.2 | 0.0501, 0.19 | 0.0125, 0.2 | 35.9 | 5.3 | 8.27/25.12 | 8.7/26.87 | 12.0 |

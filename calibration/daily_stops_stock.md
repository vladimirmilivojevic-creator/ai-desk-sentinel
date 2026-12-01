# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 280 | -0.4048, -0.63 | -0.9379, -1.58 | -0.5801, -1.04 | -0.6722, -1.15 | -0.6281, -1.13 | -0.5166, -0.87 | 25.3 | 0.4 | 5.13/14.77 | 4.06/15.54 | 10.35 |
| D_MOM_L21_z0.5 | 240 | 0.6495, 1.32 | 0.4416, 0.82 | 0.5451, 1.03 | 0.472, 1.04 | 0.4438, 0.98 | 0.5738, 1.08 | 22.6 | 0.4 | 4.42/14.55 | 4.52/16.92 | 10.46 |
| D_MOM_L14_z1.0 | 76 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 178 | -0.9306, -1.06 | -1.0882, -1.45 | -1.0248, -1.53 | -0.9859, -1.23 | -1.0046, -1.26 | -0.8287, -1.02 | 24.0 | 1.2 | 5.42/16.5 | 3.62/14.35 | 11.36 |
| D_CSM_mom_L14 | 150 | 0.4567, 0.54 | -0.2761, -0.59 | -0.0794, -0.28 | 0.1546, 0.25 | 0.182, 0.25 | 0.3832, 0.46 | 25.5 | 1.4 | 5.13/15.31 | 4.06/18.13 | 11.51 |
| D_CSM_mom_L30 | 123 | 0.4382, -0.32 | -0.0694, -0.52 | 0.2424, 0.07 | -0.0538, -0.68 | 0.0434, -0.55 | 0.3034, -0.32 | 22.0 | 0.8 | 4.55/15.36 | 5.33/17.44 | 10.67 |

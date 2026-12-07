# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 292 | -0.5092, -0.94 | -1.015, -1.91 | -0.6278, -1.3 | -0.769, -1.46 | -0.726, -1.44 | -0.6173, -1.16 | 25.4 | 0.4 | 5.13/15.03 | 4.17/15.54 | 10.6 |
| D_MOM_L21_z0.5 | 246 | 0.6869, 1.36 | 0.4947, 0.9 | 0.6122, 1.17 | 0.5138, 1.08 | 0.4863, 1.02 | 0.6131, 1.12 | 22.5 | 0.4 | 4.54/14.63 | 4.64/17.39 | 10.57 |
| D_MOM_L14_z1.0 | 78 | -0.3966, 0.03 | -0.282, 0.24 | -0.3837, -0.28 | -0.3233, 0.08 | -0.4151, 0.02 | -0.4151, 0.02 | 19.7 | 0.0 | 5.12/12.72 | 3.46/14.43 | 9.84 |
| D_CSM_mom_L7 | 187 | -0.9502, -0.88 | -0.9389, -1.03 | -1.0631, -1.64 | -0.8769, -0.91 | -0.8948, -0.95 | -0.7259, -0.74 | 24.2 | 1.1 | 5.46/17.26 | 3.64/14.58 | 11.56 |
| D_CSM_mom_L14 | 154 | 0.4986, 0.67 | -0.1547, -0.32 | 0.065, 0.06 | 0.2083, 0.41 | 0.2347, 0.41 | 0.4293, 0.59 | 25.3 | 1.3 | 5.13/16.06 | 4.09/19.98 | 11.6 |
| D_CSM_mom_L30 | 129 | 0.4827, -0.28 | 0.0205, -0.44 | 0.3569, 0.2 | -0.0295, -0.66 | 0.0637, -0.53 | 0.3131, -0.31 | 22.0 | 0.8 | 4.48/15.36 | 5.33/17.44 | 10.67 |

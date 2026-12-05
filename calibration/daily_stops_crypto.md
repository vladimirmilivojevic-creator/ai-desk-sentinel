# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa crypto

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 2866 | 0.1124, -0.44 | 0.0541, -0.65 | 0.1987, -0.29 | 0.1179, -0.79 | 0.0646, -0.92 | 0.0532, -0.97 | 29.1 | 3.6 | 6.92/21.53 | 7.93/24.87 | 12.0 |
| D_MOM_L21_z0.5 | 2550 | 0.7293, 2.23 | 0.1484, 1.06 | 0.0905, 0.5 | 0.4226, 1.25 | 0.4104, 1.19 | 0.3686, 0.99 | 31.1 | 4.5 | 7.62/20.52 | 7.7/25.56 | 12.0 |
| D_MOM_L14_z1.0 | 734 | 2.5692, 2.75 | 1.073, 1.23 | 0.0015, -0.43 | 1.4593, 1.29 | 1.4609, 1.34 | 1.497, 1.4 | 34.7 | 8.9 | 8.34/21.98 | 9.39/33.89 | 12.0 |
| D_CSM_mom_L7 | 1295 | -0.024, 0.3 | -0.0079, 0.07 | -0.2687, -0.72 | -0.0122, 0.04 | -0.0101, 0.05 | -0.2073, -0.43 | 33.9 | 5.0 | 8.22/24.28 | 7.92/25.78 | 12.0 |
| D_CSM_mom_L14 | 1076 | 0.5419, 0.59 | 0.3096, 0.55 | 0.3812, 0.99 | 0.5333, 0.79 | 0.5201, 0.77 | 0.3864, 0.52 | 34.4 | 5.0 | 7.85/24.88 | 8.29/28.34 | 12.0 |
| D_CSM_mom_L30 | 921 | 0.6125, 1.05 | 0.0352, 0.17 | 0.03, -0.0 | 0.0665, 0.21 | 0.0676, 0.21 | 0.0301, 0.21 | 35.8 | 5.1 | 8.25/24.95 | 8.67/26.83 | 12.0 |

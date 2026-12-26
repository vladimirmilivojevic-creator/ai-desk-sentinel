# Dnevna pravila: fiksno drzanje (testirano) prema stopu i cilju (uzivo), H=7 dana, grupa stock

Neto posle troska 0.23%. Ulaz na zatvaranju svece. 'uzivo' = stop 2,5 x ATR (3-12%), cilj 3 x stop; 'uzi' 1,5 x ATR (2-8%); 'siri' 4 x ATR (5-20%); 'x20' fiksan stop 20% i cilj 60%; 'x20bez' stop 20% bez cilja. Prinos po trejdu je SIROV (nije oduzet prinos korpe), pa se poredi samo izmedju nacina za isto pravilo.

| pravilo | n | fiksno srednje %, t | uzivo srednje %, t | uzi srednje %, t | siri srednje %, t | x20 srednje %, t | x20bez srednje %, t | pogodjen stop uzivo % | pogodjen cilj uzivo % | MAE p50/p90 % | MFE p50/p90 % | uzivo stop (medijana) % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_MOM_L7_z0.5 | 325 | -0.7665, -1.34 | -1.2278, -2.39 | -0.7619, -1.61 | -1.1048, -2.05 | -1.0664, -2.02 | -0.969, -1.73 | 25.6 | 0.3 | 5.24/15.31 | 4.19/14.53 | 10.7 |
| D_MOM_L21_z0.5 | 264 | 0.7734, 1.44 | 0.5945, 1.01 | 0.7501, 1.43 | 0.5454, 0.96 | 0.52, 0.91 | 0.637, 1.01 | 21.9 | 0.4 | 4.42/14.63 | 4.85/17.44 | 10.48 |
| D_MOM_L14_z1.0 | 84 | -0.6346, -0.22 | -0.4144, 0.07 | -0.4655, -0.42 | -0.5172, -0.13 | -0.6518, -0.23 | -0.6518, -0.23 | 19.5 | 0.0 | 4.72/12.72 | 3.49/13.87 | 9.52 |
| D_CSM_mom_L7 | 209 | -1.0249, -1.16 | -1.0365, -1.35 | -0.9734, -1.74 | -1.0147, -1.3 | -1.0306, -1.33 | -0.881, -1.12 | 25.4 | 1.0 | 5.65/17.31 | 3.93/15.49 | 12.0 |
| D_CSM_mom_L14 | 175 | 0.2463, 0.58 | -0.4901, -0.65 | -0.1896, -0.2 | -0.0746, 0.25 | -0.0508, 0.25 | 0.1239, 0.45 | 25.7 | 1.2 | 5.27/17.02 | 4.46/17.77 | 11.88 |
| D_CSM_mom_L30 | 141 | 0.4764, -0.34 | -0.0427, -0.54 | 0.1982, 0.03 | 0.0203, -0.72 | 0.1029, -0.59 | 0.3252, -0.37 | 22.5 | 0.7 | 4.48/15.36 | 5.5/17.08 | 10.73 |

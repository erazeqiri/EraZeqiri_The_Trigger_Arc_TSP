
# The Trigger Arc TSP

## 1. Përshkrimi i projektit

Ky projekt trajton problemin Trigger Arc Traveling Salesman Problem
(TA-TSP), të prezantuar në konkurrimin MESS 2024.

Qëllimi i projektit është gjetja e një qarku Hamiltonian me kosto
sa më të vogël në një graf të orientuar, ku kalimi nëpër harqe
të caktuara mund të ndryshojë koston e harqeve të tjera përmes
relacioneve Trigger Arc.

Ndryshe nga problemi klasik TSP, kostoja totale nuk varet vetëm
nga harqet e përzgjedhura, por edhe nga renditja e kalimit nëpër to.

## 2. Objektivat e projektit

- Leximi dhe përpunimi i instancave zyrtare.
- Modelimi i problemit përmes grafeve të orientuara.
- Gjenerimi i rrugëve fillestare të vlefshme.
- Llogaritja e saktë e kostos duke respektuar relacionet Trigger Arc.
- Implementimi i algoritmeve të optimizimit.
- Minimizimi i kostos totale të rrugëve.
- Testimi i të gjitha 55 instancave zyrtare.
- Krahasimi i rezultateve dhe kohës së ekzekutimit.
- Verifikimi i vlefshmërisë së zgjidhjeve përfundimtare.

## 3. Algoritmet dhe teknikat e implementuara

- Gjenerimi i rrugës fillestare (Initial Route Generation)
- Brute Force
- Simulated Annealing (SA)
- Multi-start Simulated Annealing
- Local Search
- Iterated Local Search
- Segment Relocation
- Trigger-Aware Search
- Trigger-Guided Search
- Warm Start Optimization

Këto metoda janë përdorur për të eksploruar zgjidhje të ndryshme
dhe për të përmirësuar gradualisht koston e rrugëve.

## 4. Teknologjitë dhe mjetet e përdorura

- Python – implementimi i algoritmeve.
- Visual Studio Code – zhvillimi i kodit.
- Git dhe GitHub – menaxhimi i versioneve të projektit.
- Kaggle – eksperimentimi dhe analiza e rezultateve.
- NumPy – përpunimi numerik.
- Pandas – përpunimi dhe krahasimi i rezultateve.
- Matplotlib – paraqitja grafike e rezultateve.
- Pytest – testimi automatik i kodit.

## 5. Struktura e projektit

```text
EraZeqiri_The_Trigger_Arc_TSP/
├── data/
├── results/
├── src/
│   ├── brute_force.py
│   ├── cost_calculator.py
│   ├── instance_analysis.py
│   ├── iterated_local_search.py
│   ├── local_search.py
│   ├── parser.py
│   ├── simulated_annealing.py
│   ├── trigger_aware_search.py
│   ├── validator.py
│   └── warm_start_batch.py
├── tests/
├── requirements.txt
├── trigger_arc_tsp_analysis.ipynb
└── README.md
```

### Përshkrimi i skedarëve kryesorë

| Skedari | Përshkrimi |
|---|---|
| parser.py | Leximi dhe përpunimi i instancave. |
| validator.py | Kontrollimi i vlefshmërisë së rrugëve. |
| cost_calculator.py | Llogaritja e kostos duke respektuar relacionet Trigger Arc. |
| brute_force.py | Kërkimi shterues i zgjidhjeve. |
| instance_analysis.py | Analiza e karakteristikave të instancave. |
| simulated_annealing.py | Implementimi i algoritmit Simulated Annealing. |
| local_search.py | Përmirësimi lokal i zgjidhjeve. |
| iterated_local_search.py | Kërkimi lokal i përsëritur. |
| trigger_aware_search.py | Optimizimi duke marrë parasysh relacionet Trigger Arc. |
| warm_start_batch.py | Optimizimi duke filluar nga zgjidhjet më të mira ekzistuese. |
| tests/ | Testet automatike të projektit. |
| results/ | Ruajtja e rezultateve eksperimentale. |

## 6. Testimi i instancave

Projekti është testuar në të gjitha 55 instancat zyrtare
të konkurrimit:

- First Release: 21 instanca.
- Second Release: 34 instanca.
- Gjithsej: 55 instanca.

## 7. Rezultatet eksperimentale

Gjatë zhvillimit të projektit janë realizuar disa faza
të optimizimit.

| Faza e optimizimit | Kostoja totale |
|---|---:|
| Baseline | 5664.62 |
| Multi-start Simulated Annealing | 5049.26 |
| Segment Relocation | 4960.47 |
| Best Combined Results | 4945.60 |
| Trigger-Aware Search | 4943.35 |
| Trigger-Guided Search | 4938.62 |
| Warm Start Optimization | 4724.46 |

Rezultatet tregojnë një zvogëlim gradual të kostos totale
me aplikimin e metodave të ndryshme të optimizimit.

## 8. Rezultatet përfundimtare

| Treguesi | Rezultati |
|---|---:|
| Numri total i instancave | 55 |
| Instancat e verifikuara | 55/55 |
| Kostoja fillestare | 5664.62 |
| Kostoja para Warm Start | 4938.62 |
| Kostoja përfundimtare | 4724.46 |
| Zvogëlimi total i kostos | 940.16 |
| Përmirësimi i përgjithshëm | 16.60% |
| Zvogëlimi i kostos me Warm Start | 214.16 |
| Përmirësimi me Warm Start | 4.34% |
| Instancat e përmirësuara me Warm Start | 44 |
| Instancat e pandryshuara | 11 |
| Instancat e përkeqësuara | 0 |
| Koha e ekzekutimit të Warm Start | 3704.93 sekonda |
| Verifikimi përfundimtar | PASSED |

## 9. Verifikimi i rezultateve

Zgjidhjet përfundimtare janë verifikuar lokalisht përmes
kontrollimit të vlefshmërisë së rrugëve dhe rillogaritjes
së kostove.

Rezultati i verifikimit:

```text
Verified instances: 55/55
Total recalculated cost: 4724.46
Improved instances: 44
Unchanged instances: 11
Worse instances: 0
Verification: PASSED
```

## 10. Instalimi i projektit

Klonimi i repository-t:

```bash
git clone https://github.com/erazeqiri/EraZeqiri_The_Trigger_Arc_TSP.git
cd EraZeqiri_The_Trigger_Arc_TSP
```

Instalimi i librarive të nevojshme:

```bash
pip install -r requirements.txt
```

Instancat zyrtare duhet të vendosen në direktoriumet
përkatëse brenda folderit `data/instances/`.

## 11. Ekzekutimi i testeve

Për ekzekutimin e testeve automatike përdoret komanda:

```bash
python -m pytest
```

## 12. Analiza e rezultateve në Kaggle

Kaggle është përdorur për analizën eksperimentale,
krahasimin e metodave të optimizimit dhe paraqitjen
grafike të rezultateve.

Notebook-u i projektit:

[The Trigger Arc TSP – Kaggle Notebook](https://www.kaggle.com/code/erazeqiri/the-trigger-arc-tsp)

Rezultatet përfundimtare janë ruajtur në skedarin:

```text
results/warm_start_55_results.csv
```

## 13. Kufizimet e projektit

Algoritmet heuristike dhe metaheuristike të implementuara
synojnë të gjejnë zgjidhje me kosto sa më të vogël, por nuk
garantojnë gjetjen e optimumit global.

Rezultatet e raportuara janë rezultate eksperimentale
të verifikuara lokalisht dhe nuk përfaqësojnë një renditje
zyrtare në tabelën e konkurrimit.

## 14. Përfundimi

Përmes kombinimit të algoritmeve dhe teknikave të ndryshme
të optimizimit është arritur një përmirësim i konsiderueshëm
i rezultateve fillestare.

Kostoja totale është zvogëluar nga 5664.62 në 4724.46,
duke arritur një përmirësim të përgjithshëm prej 16.60%.

Të gjitha 55 instancat janë verifikuar me sukses.
Optimizimi me Warm Start ka përmirësuar 44 instanca,
ndërsa 11 kanë mbetur të pandryshuara dhe asnjë instancë
nuk është përkeqësuar.

Projekti demonstron zbatimin praktik të strukturave të
të dhënave, teorisë së grafeve dhe algoritmeve të optimizimit
në zgjidhjen e një problemi kompleks kombinatorik.

## 15. Autorja

**Era Zeqiri**

Universiteti i Prishtinës

Fakulteti i Inxhinierisë Elektrike dhe Kompjuterike (FIEK)

Lënda: Algoritme dhe Struktura të të Dhënave

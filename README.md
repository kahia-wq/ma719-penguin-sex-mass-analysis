# MA719 Individual Project: Penguin Body Mass by Sex and Species

**Research Question:** Do male penguins weigh more than female penguins across the three Palmer Archipelago species (*Adelie*, *Chinstrap*, and *Gentoo*), and by how much?

**Main Finding:** Across the `133` complete observations in `penguins.csv`, male penguins weigh **`682.2 g` (`17.8%`)** more than females on average (`4,513.2 g` vs `3,830.9 g`). This male weight advantage holds consistently within every species: **`+624.0 g` (`18.3%`)** in *Adelie*, **`+542.2 g` (`15.7%`)** in *Chinstrap*, and **`+740.2 g` (`15.8%`)** in *Gentoo*.

## Repository Files
- `penguin_sex_mass_analysis.ipynb` — Main Jupyter notebook loading and checking `penguins.csv`, cleaning missing values, calling the helper functions, producing two charts, and running the `pytest` suite.
- `analysis_utils.py` — Three documented Python functions (`classify_mass_tier`, `summarize_group_masses`, and `compute_sex_mass_gap`).
- `test_analysis.py` — Five `pytest` unit and integration tests covering normal cases and boundary/edge cases (`empty` DataFrame, `single` row, `None`/`NaN`, exact `4500.0 g` cutoff, and missing sex group).
- `penguins.csv` — Lab CSV dataset (`140` rows, `7` columns) from the Palmer Archipelago penguin measurements (Gorman et al., 2014).
- `README.md` — Project overview, file descriptions, and main finding.

## How to Run
```bash
pytest -v test_analysis.py
```
Open `penguin_sex_mass_analysis.ipynb` in Jupyter Notebook and run **Kernel -> Restart & Run All**.

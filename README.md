# Island Hopper

## Project Overview

This project explores flight route optimization using Python and graph theory. The main objective is to analyze possible flight connections between airports under aircraft range constraints.

## Dataset

The airport dataset is obtained from OurAirports. After data cleaning, 5,282 medium and large airports are retained for analysis.

## Methodology

- Data loading and cleaning using Pandas.
- Distance calculation using the Haversine formula.
- Airport network construction using NetworkX.
- Route optimization using graph algorithms.
- Data visualization using Matplotlib.

## Main Results

| Research Question | Result |
|---|---|
| Is Sydney reachable from Milan? | Yes |
| Minimum number of intermediate stops | 8 |
| Minimum travel time | 45.94 hours |
| Farthest airport within 10 stops | Inia William Tuuta Memorial Airport |
| Distance to the farthest airport | 19,557.77 km |

## Project Structure

- `data/` — Airport dataset.
- `src/` — Python functions and modules.
- `notebooks/` — Main analysis and results.
- `results/` — Generated visualizations.
- `requirements.txt` — Required Python packages.

## How to Run

1. Install the required packages using `pip install -r requirements.txt`.
2. Open JupyterLab.
3. Open the notebook in the `notebooks` folder.
4. Run the cells in order.

## Data Source

[OurAirports](https://ourairports.com/data/)

## Conclusion

This project demonstrates how Python and graph theory can be applied to flight network analysis and route optimization.
# Titanic Exploratory Data Analysis

This project explores the Titanic passenger dataset and compares factors associated with passenger survival. The analysis is contained in `titanic_eda.ipynb` and uses the 891-passenger `train.csv` dataset.

## Key Findings

- Overall survival rate: **38.4%**.
- Gender: **74.2%** of female passengers survived, compared with **18.9%** of male passengers.
- Passenger class: **63.0%** survived in first class, **47.3%** in second class, and **24.2%** in third class.
- The strongest combined pattern is the difference by both gender and class: **96.8%** of first-class female passengers survived, compared with **13.5%** of third-class male passengers.
- `Age` contains 177 missing values and `Embarked` contains 2; `Cabin` contains 687 missing values.

## Analysis

The notebook covers:

- Loading and inspecting the passenger data
- Handling missing values in `Age` and `Embarked`
- Survival rates by gender and passenger class
- Passenger distributions by age and fare groups
- Combined survival analysis for gender and passenger class
- Logistic regression for survival prediction

## Visualizations

| Visualization | Preview |
|---|---|
| Survival by gender | ![Survival rate by gender](images/titanic_survival_rate_by_gender.png) |
| Survival by passenger class | ![Survival rate by passenger class](images/titanic_survival_rate_by_class.png) |
| Survival by gender and passenger class | ![Survival by gender and passenger class](images/titanic_survival_by_sex_and_class.png) |
| Overall survival proportions | ![Survival proportions](images/titanic_survival_pie_chart.png) |
| Age and fare by survival status | ![Age and fare by survival status](images/titanic_age_fare_survival_scatter.png) |

## Project Files

- `titanic_eda.ipynb` - Main Jupyter notebook containing the EDA and logistic regression.
- `train.csv` - Titanic passenger training data.
- `images/` - Exported analysis charts.
- `LICENSE` - Project license.

## Requirements

- Python 3
- Jupyter Notebook or JupyterLab
- pandas
- matplotlib
- scikit-learn

## Getting Started

From the project directory, create a virtual environment, install the Python dependencies, and launch Jupyter:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

Open `titanic_eda.ipynb` and run the cells in order. Keep `train.csv` in the project directory so the notebook can load it.
# Yale_Public_Finance_Research
Reproducible panel-econometric research on public debt, government interest burdens, and private-sector credit in Sub-Saharan Africa (2000–2023).

# Public Debt, Government Interest Burdens, and Private-Sector Credit in Sub-Saharan Africa

**A Reproducible Panel-Econometric Research Project | 2000–2023**

- **Research Area:** Public Finance and Financial Regulation
- **Researcher:** Solomon Dejenie
- **Status:** Independent academic research and coding sample
- **Data Source:** World Bank — World Development Indicators (WDI)

---

## 1. Project Overview

This project investigates the relationship between public-sector debt, government interest-payment burdens, and domestic private-sector credit in Sub-Saharan Africa over the period 2000–2023.

The research examines whether fiscal conditions are associated with private-sector credit availability while accounting for country-specific characteristics and common macroeconomic shocks.

Using country-year panel data from the World Bank's World Development Indicators (WDI), the study applies two-way fixed-effects (TWFE) econometric models, country-clustered standard errors, and independent numerical verification of regression coefficients.

The project emphasizes transparent empirical methods, reproducible Python programming, and careful interpretation of econometric evidence.

---

## 2. Research Questions

1. Is higher central-government debt associated with lower domestic private-sector credit?
2. Are government interest-payment burdens associated with private-sector credit?
3. Do the estimated relationships remain robust across alternative model specifications?
4. How do missing observations and differences in country coverage affect empirical results?

---

## 3. Data and Variables

- **Source:** World Bank — World Development Indicators (WDI)
- **Period:** 2000–2023
- **Geographic coverage:** Sub-Saharan Africa
- **Unit of analysis:** Country-year observations

| Variable | Description |
|---|---|
| `private_credit_gdp` | Domestic credit to private sector (% of GDP) |
| `central_gov_debt_gdp` | Central-government debt measure |
| `interest_payments_expense` | Government interest-payment measure |
| `gdp_growth` | GDP growth |
| `inflation` | Inflation |
| `tax_revenue_gdp` | Tax revenue (% of GDP) |

Exact indicator definitions, units, and coverage are documented using the corresponding source metadata.

---

## 4. Econometric Methodology

The principal empirical framework is a two-way fixed-effects panel regression:

$$
Credit_{it} = \beta_1 Fiscal_{it} + \gamma' X_{it} + \alpha_i + \lambda_t + \varepsilon_{it}
$$

Where:

- $Credit_{it}$ — Domestic private-sector credit.
- $Fiscal_{it}$ — Public-debt or interest-payment measure.
- $X_{it}$ — Macroeconomic control variables.
- $\alpha_i$ — Country fixed effects.
- $\lambda_t$ — Year fixed effects.
- $\varepsilon_{it}$ — Error term.

### Estimation and Validation

- Two-way fixed-effects estimation using `statsmodels`.
- Country-clustered standard errors where specified.
- Alternative model specifications and sample-sensitivity analysis.
- Independent coefficient verification using `numpy.linalg.lstsq`.
- Data-quality, missingness, and sample-composition diagnostics.

The independent least-squares procedure checks numerical coefficient reproduction. It does not independently establish causal validity or verify statistical inference.

---

## 5. Repository Structure

```
Yale_Public_Finance_Research/
│
├── README.md
├── requirements.txt
├── main.py
│
├── config/
├── src/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── Yale_PreDoctoral_Python_Coding_Sample.ipynb
│
├── outputs/
│   ├── figures/
│   ├── tables/
│   ├── diagnostics/
│   └── logs/
│
└── docs/
    └── research_writing_sample.pdf
```

> **Note:** This is the intended project structure. The final repository should list only files and folders that have actually been created.

---

## 6. Technology Stack

- **Language:** Python
- **Data manipulation:** pandas, NumPy
- **Econometrics:** statsmodels
- **Visualization:** Matplotlib
- **Interactive environment:** Jupyter Notebook / JupyterLab
- **Version control:** Git and GitHub
- **Data source:** World Bank WDI

---

## 7. Reproducibility

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Notebook-based implementation

```bash
jupyter lab
```

Open the research notebook in the `notebooks/` directory and execute the analysis sequentially.

### Script-based implementation

```bash
python main.py
```

All tables, figures, diagnostics, and a machine-readable run log are written to `outputs/`.

The final repository should include the actual environment requirements and instructions for obtaining the source data.

---

## 8. Research Limitations

The analysis recognizes several empirical limitations:

- **Uneven data availability.** Public-finance indicators are reported inconsistently across countries and years. Central-government debt, in particular, has very low coverage in the initial panel.
- **Sample composition differences.** Estimation samples differ across model specifications, limiting direct comparison of coefficients.
- **Small number of clusters.** Conventional cluster-robust inference may be unreliable when the number of country clusters is small.
- **Endogeneity and reverse causality.** Government borrowing and private-sector credit may influence one another; the analysis does not implement a causal identification strategy.
- **Definitional inconsistencies.** Fiscal-indicator definitions and reporting practices differ across countries.

The findings should therefore be interpreted as **conditional empirical associations** rather than established causal effects.

---

## 9. Academic Contribution

This project demonstrates practical research capabilities in:

- Applied public-finance research.
- International macroeconomic panel-data analysis.
- Econometric modeling and statistical inference.
- Reproducible Python-based research.
- Data validation and missing-data diagnostics.
- Independent computational verification.
- Research documentation and empirical interpretation.

---

## 10. References

Cameron, A. C., & Miller, D. L. (2015). A practitioner's guide to cluster-robust inference. *Journal of Human Resources, 50*(2), 317–372. https://doi.org/10.3368/jhr.50.2.317

Colak, G., Habimana, O., & Korkeamäki, T. (2025). The effects of government debt on corporate borrowing in developing economies: Evidence from Africa. *Journal of International Business Studies, 56*, 874–900. https://doi.org/10.1057/s41267-025-00791-1

Mbate, M. (2013). Domestic debt, private sector credit and economic growth in Sub-Saharan Africa. *African Development Review, 25*(4), 434–446. https://doi.org/10.1111/1467-8268.12040

World Bank. (2026). World Development Indicators. World Bank DataBank. https://databank.worldbank.org/source/world-development-indicators

World Bank. (2026). World Bank Indicators API documentation. https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation

---

## 11. Researcher

**Solomon Dejenie**
MScFE Candidate | Foundations of Financial Engineering (WQU)
Computer Science and Data Instructor | Econometrics and Data Analysis

- **GitHub:** [github.com/solomon-dejenie](https://github.com/solomon-dejenie)
- **LinkedIn:** [linkedin.com/in/solomon-dejenie](https://www.linkedin.com/in/solomon-dejenie/)

---

> **Disclaimer:** This repository is an independent academic research and coding sample. It does not represent an official Yale University project, endorsement, or affiliation.

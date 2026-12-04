
# Public Debt and Private-Sector Credit in Sub-Saharan Africa

## Yale Pre-Doctoral Fellowship Research Portfolio
### Research Area: Public Finance and Financial Regulation

**Author:** Solomon Dejenie  
**Research Period:** 2000–2023  
**Geographic Coverage:** Sub-Saharan Africa  
**Research Methods:** Panel Data Econometrics, Two-Way Fixed Effects, Robustness Analysis  
**Programming:** Python, Pandas, NumPy, Statsmodels, Matplotlib, Jupyter Notebook

---

## 1. Research Overview

This independent empirical research project investigates the relationship between public debt, government interest-payment burdens, and private-sector credit in Sub-Saharan African economies.

The study examines how public-sector borrowing and debt-servicing obligations are associated with domestic private-sector credit, an important indicator of financial development and economic activity.

Using country-year panel data and applied econometric techniques, the project develops an empirical framework for examining the relationship between fiscal conditions and private-sector financial development.

The research demonstrates my interests and practical capabilities in:

- Public Finance and Financial Regulation.
- Development Economics.
- Applied Econometrics and Panel Data Analysis.
- Financial Development and Credit Markets.
- Python-Based Empirical Research.
- Reproducible Statistical Computing.

This portfolio was developed to demonstrate my preparation for pre-doctoral research opportunities and academic research collaboration.

---

## 2. Research Questions

The empirical analysis is guided by four principal questions:

1. What is the relationship between public debt and private-sector credit in Sub-Saharan African economies?
2. How is the government interest-payment burden associated with private-sector credit?
3. Do the estimated relationships change when public debt and interest-payment burdens are examined jointly?
4. How robust are the findings across alternative specifications and estimation samples?

The research investigates these relationships empirically without presuming that public borrowing necessarily crowds out private-sector lending.

---

## 3. Research Data

The project uses economic and financial indicators from the World Bank's World Development Indicators (WDI).

### Dataset Characteristics

| Component | Description |
|---|---|
| Geographic coverage | Sub-Saharan Africa |
| Study period | 2000–2023 |
| Unit of observation | Country-year |
| Data structure | Panel dataset |
| Primary outcome | Private-sector credit (% of GDP) |
| Main explanatory variables | Public debt and interest-payment burden |
| Control variables | GDP growth, inflation, government consumption, trade openness |

### Data Source

- [World Bank — World Development Indicators](https://databank.worldbank.org/source/world-development-indicators)

The data preparation process includes:

- Data acquisition and integration.
- Country identification and mapping.
- Missing-data and coverage assessment.
- Duplicate observation checks.
- Panel construction and validation.
- Analytical sample preparation.

---

## 4. Empirical Methodology

The project employs panel-data econometric methods to examine the conditional relationships between fiscal indicators and private-sector credit.

### Model A: Public Debt

Examines the relationship between public debt and private-sector credit, controlling for relevant economic characteristics and fixed effects.

### Model B: Government Interest-Payment Burden

Examines the association between government interest-payment obligations and private-sector credit.

### Model C: Joint Specification

Includes public debt and interest-payment burden jointly to examine their conditional associations with private-sector credit.

### Econometric Techniques

- Two-Way Fixed Effects (TWFE).
- Country fixed effects.
- Year fixed effects.
- Country-clustered standard errors.
- Alternative model specifications.
- Robustness and sensitivity analysis.
- Independent coefficient verification using NumPy linear algebra.

The baseline econometric implementation uses Python and Statsmodels. Independent coefficient verification is conducted using `numpy.linalg.lstsq`.

**Interpretation:** The estimated coefficients represent conditional associations. The observational panel design does not, by itself, establish causal effects.

---

## 5. Research Portfolio Showcase

The following materials provide direct access to my academic writing, computational implementation, and empirical research outputs.

### A. Research Writing Sample

**Public Debt and Private-Sector Credit in Sub-Saharan Africa: An Empirical Panel Data Analysis**

The writing sample presents:

- Research motivation and background.
- Relevant academic literature.
- Research questions and hypotheses.
- Data sources and variable definitions.
- Empirical methodology.
- Econometric results and interpretation.
- Robustness and sensitivity analysis.
- Research limitations and conclusions.
- Academic references.

**[VIEW RESEARCH WRITING SAMPLE (PDF)](docs/Yale_Public_Finance_Writing_Sample.pdf)**

### B. Python Coding Sample

**Reproducible Empirical Research and Econometric Analysis**

The Jupyter Notebook demonstrates the computational implementation of the research project, including:

- Data acquisition and preparation.
- Exploratory data analysis.
- Data quality and coverage diagnostics.
- Panel-data construction.
- Two-Way Fixed Effects estimation.
- Clustered standard errors.
- Alternative specifications.
- Robustness analysis.
- Independent coefficient verification.
- Automated tables, figures, and documentation.

**[VIEW PYTHON CODING SAMPLE (JUPYTER NOTEBOOK)](notebooks/Yale_PreDoctoral_Python_Coding_Sample.ipynb)**

### C. Empirical Research Outputs

The project generates supporting analytical materials, including:

- Regression result tables.
- Data coverage and quality diagnostics.
- Econometric figures and visualizations.
- Robustness analysis results.
- Independent verification outputs.
- Model summaries.
- Reproducibility log in JSON format.

**[EXPLORE RESEARCH OUTPUTS](outputs/)**

---

## 6. Reproducibility and Research Workflow

The project follows a structured computational workflow designed to support transparency and reproducibility.

| Stage | Research Activity |
|---|---|
| 1 | Data acquisition |
| 2 | Data cleaning and preparation |
| 3 | Data quality assessment |
| 4 | Panel construction and validation |
| 5 | Exploratory data analysis |
| 6 | Baseline econometric estimation |
| 7 | Alternative model specifications |
| 8 | Robustness and sensitivity analysis |
| 9 | Independent coefficient verification |
| 10 | Research documentation and output generation |

The project uses structured source code, Jupyter notebooks, CSV tables, PNG figures, and JSON documentation.

---

## 7. Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Econometric Estimation | Statsmodels |
| Numerical Verification | NumPy Linear Algebra |
| Statistical Computing | SciPy |
| Visualization | Matplotlib |
| Research Environment | Jupyter Notebook, JupyterLab |
| Documentation | Markdown, JSON, CSV |
| Version Control | Git, GitHub |

---

## 8. Repository Structure

```text
yale-public-finance-research/
│
├── README.md
│
├── docs/
│   └── Yale_Public_Finance_Writing_Sample.pdf
│
├── notebooks/
│   └── Yale_PreDoctoral_Python_Coding_Sample.ipynb
│
├── src/
│   └── research modules and analytical scripts
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
│   ├── tables/
│   ├── figures/
│   ├── model_summaries.txt
│   └── run_log.json
│
├── requirements.txt
│
└── LICENSE
```

---

## 9. Research Limitations

The empirical analysis recognizes several important methodological considerations:

- Uneven data availability across countries and years.
- Missing observations in important fiscal and financial indicators.
- Differences in country-specific economic structures.
- Potential endogeneity and reverse causality.
- Sensitivity to estimation sample composition.
- Dependence of results on model specifications.

These considerations are taken into account when interpreting the estimates and discussing the implications of the findings.

In particular, fixed-effects estimation alone does not resolve all potential endogeneity concerns.

---

## 10. Research Interests

My broader academic and professional research interests include:

- Public Finance and Fiscal Policy.
- Financial Regulation and Financial Development.
- Public Debt and Domestic Credit Markets.
- Development Economics.
- Applied Econometrics and Panel Data.
- Financial Institutions and Economic Growth.
- Quantitative Research and Statistical Computing.

---

## 11. About the Researcher

### Solomon Dejenie

I am a Computer Science and Data Analytics professional with over eight years of experience in computer science instruction, programming, applied statistics, and technical mentoring.

My academic background includes:

- Bachelor of Science in Computer Science — Addis Ababa University.
- Diploma of Computer Science — RMIT University.
- Foundation of Financial Engineering (FFE) — WorldQuant University.
- Master of Science in Financial Engineering (MScFE) — WorldQuant University (Candidate).

My research interests combine computational methods, econometrics, financial engineering, and empirical economic research.

I am particularly interested in applying quantitative and empirical methods to questions involving public finance, financial regulation, and economic development.

---

## 12. Professional Profiles and Contact

| Platform | Link |
|---|---|
| GitHub | [Solomon Dejenie](https://github.com/solomon-dejenie) |
| LinkedIn | [Professional Profile](https://www.linkedin.com/in/solomon-dejenie/) |
| Credly | [Financial Engineering Credential](https://www.credly.com/badges/0255460d-39cd-4577-9716-aaca8fd392f2/public_url) |
| Email | [soldm7@yahoo.com](mailto:soldm7@yahoo.com) |

---

## 13. Research Portfolio Statement

> My objective is to contribute to rigorous empirical research through computational methods, econometric analysis, and transparent, reproducible research practices. This project reflects my interest in understanding the relationship between public financial policy, financial development, and private-sector economic activity.

---

**Research Portfolio | Solomon Dejenie | Public Finance & Financial Regulation**

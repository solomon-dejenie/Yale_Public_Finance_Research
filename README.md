
# PUBLIC DEBT AND PRIVATE-SECTOR CREDIT IN SUB-SAHARAN AFRICA

### A Reproducible Empirical Analysis Using Python

**Yale Tobin Pre-Doctoral Fellowship | Research Portfolio**

**Research Area:** Public Finance and Financial Regulation
**Presented By:** Solomon Dejenie

---

## RESEARCH PORTFOLIO

| Researcher | Research Period | Geographic Coverage |
|---|---|---|
| **Solomon Dejenie** | 2000–2023 | Sub-Saharan Africa |

| Research Dimension | Description |
|---|---|
| Primary Research Area | Public Finance and Financial Regulation |
| Empirical Focus | Public Debt, Interest Burdens, and Private-Sector Credit |
| Research Methods | Panel Data Econometrics, Two-Way Fixed Effects, Robustness Analysis |
| Programming Language | Python |
| Research Environment | Jupyter Notebook and JupyterLab |
| Data Source | World Bank — World Development Indicators |

---

# 01. RESEARCH OVERVIEW

This empirical research project investigates the relationship between public debt, government interest-payment burdens, and private-sector credit in Sub-Saharan African economies.

The study examines how public-sector borrowing and debt-servicing obligations are associated with domestic private-sector credit, an important indicator of financial development and economic activity.

Using country-year panel data covering the period 2000–2023, the project develops a computational and econometric framework for examining the relationship between fiscal conditions and private-sector financial development.

The research uses Python for data acquisition, data preparation, statistical computing, econometric estimation, numerical verification, visualization, and reproducible research reporting.

The portfolio demonstrates practical research capabilities in:

- Public Finance and Financial Regulation.
- Development Economics.
- Applied Econometrics and Panel Data Analysis.
- Financial Development and Credit Markets.
- Python-Based Empirical Research.
- Quantitative Modeling and Statistical Computing.
- Reproducible Research and Analytical Documentation.

---

# 02. RESEARCH QUESTIONS

The empirical analysis is guided by four principal questions:

1. What is the relationship between public debt and private-sector credit in Sub-Saharan African economies?
2. How is the government interest-payment burden associated with private-sector credit?
3. Do the estimated relationships change when public debt and interest-payment burdens are examined jointly?
4. How robust are the findings across alternative specifications and estimation samples?

The research investigates these relationships empirically without presuming that public borrowing necessarily crowds out private-sector lending.

---

# 03. RESEARCH DATA

The project uses economic and financial indicators from the World Bank's World Development Indicators (WDI).

### Dataset characteristics

| Component | Description |
|---|---|
| Geographic coverage | Sub-Saharan Africa |
| Study period | 2000–2023 |
| Unit of observation | Country-year |
| Data structure | Panel dataset |
| Primary outcome | Private-sector credit (% of GDP) |
| Main explanatory variables | Public debt and interest-payment burden |
| Control variables | GDP growth, inflation, government consumption, trade openness |
| Principal data source | World Bank WDI |

**Data source:** [World Bank — World Development Indicators](https://databank.worldbank.org/source/world-development-indicators)

### Data preparation and validation

The Python workflow includes:

- Data acquisition and integration.
- Country identification and mapping.
- Missing-data and coverage assessment.
- Duplicate observation checks.
- Panel construction and validation.
- Analytical sample preparation.
- Variable transformation and descriptive analysis.

---

# 04. EMPIRICAL METHODOLOGY

The project employs panel-data econometric methods to examine conditional relationships between fiscal indicators and private-sector credit.

### Model A — Public Debt

Examines the relationship between public debt and private-sector credit, controlling for relevant economic characteristics and fixed effects.

### Model B — Government Interest-Payment Burden

Examines the association between government interest-payment obligations and private-sector credit.

### Model C — Joint Specification

Includes public debt and interest-payment burden jointly to examine their conditional associations with private-sector credit.

### Econometric techniques

- Two-Way Fixed Effects (TWFE).
- Country fixed effects.
- Year fixed effects.
- Country-clustered standard errors.
- Alternative model specifications.
- Robustness and sensitivity analysis.
- Independent coefficient verification using NumPy linear algebra.

**Interpretation:** Estimated coefficients represent conditional associations. The observational panel-data design does not, by itself, establish causal effects.

---

# 05. PYTHON RESEARCH IMPLEMENTATION

The Python implementation is the central computational component of this research portfolio. It provides an integrated workflow for data preparation, empirical analysis, econometric estimation, numerical verification, and research reporting.

**Research environment:** Python · Jupyter Notebook · JupyterLab

## Reviewer access

| Research Material | Access | Description |
|---|---|---|
| Computational Notebook | [Open yale_predoc.ipynb](Python_implementation/yale_predoc.ipynb) | Interactive Python implementation of the complete empirical research workflow. |
| Research Review Report | [Open review.html](Python_implementation/review.html) | Browser-readable research report presenting methodology, analysis, tables, figures, and findings. |
| Professional Coding Sample | [Open samplecode.pdf](Python_implementation/samplecode.pdf) | Professionally formatted academic coding sample with selected code excerpts and explanations. |

### Python implementation components

**1. Data acquisition and preparation**
- World Bank indicator acquisition.
- Data integration and transformation.
- Country and year identification.
- Missing-data assessment.
- Panel construction and validation.

**2. Exploratory data analysis**
- Descriptive statistics.
- Variable distributions.
- Country-level comparisons.
- Time-series trends.
- Data coverage visualizations.

**3. Econometric estimation**
- Two-Way Fixed Effects estimation.
- Country and year fixed effects.
- Country-clustered standard errors.
- Baseline and joint model specifications.
- Regression result summaries.

**4. Robustness and numerical verification**
- Alternative model specifications.
- Sensitivity analysis.
- Leave-one-country-out analysis, where implemented.
- Independent coefficient verification using NumPy linear algebra.

**5. Research reporting**
- Automated regression tables.
- Analytical figures.
- Model summaries.
- Execution logs.
- Reproducible research documentation.

### Python technology stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Econometric estimation | Statsmodels |
| Scientific computing | SciPy |
| Visualization | Matplotlib |
| Research environment | Jupyter Notebook, JupyterLab |
| Documentation | Markdown, JSON, CSV |
| Version control | Git, GitHub |

---

# 06. RESEARCH WRITING AND EMPIRICAL OUTPUTS

In addition to the computational implementation, the research portfolio includes academic writing and supporting analytical outputs.

### Research writing sample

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

[**Read the Research Writing Sample (PDF)**](docs/Yale_Public_Finance_Writing_Sample.pdf)

### Supporting empirical outputs

| Output | Description |
|---|---|
| Regression tables | Estimated coefficients and model results. |
| Descriptive statistics | Summary measures of analytical variables. |
| Data diagnostics | Data coverage, missingness, and sample assessment. |
| Research figures | Empirical visualizations and analytical plots. |
| Robustness outputs | Results from alternative specifications and sensitivity checks. |
| Model summaries | Statistical estimation summaries. |
| Execution logs | Computational records and reproducibility documentation. |

[**Explore Research Outputs**](outputs/)

---

# 07. REPRODUCIBILITY AND COMPUTATIONAL WORKFLOW

The project follows a structured computational workflow designed to support transparency, analytical verification, and reproducibility.

| Stage | Research Activity |
|---:|---|
| 01 | Data acquisition |
| 02 | Data cleaning and preparation |
| 03 | Data quality assessment |
| 04 | Panel construction and validation |
| 05 | Exploratory data analysis |
| 06 | Baseline econometric estimation |
| 07 | Alternative model specifications |
| 08 | Robustness and sensitivity analysis |
| 09 | Independent coefficient verification |
| 10 | Research documentation and output generation |

### Reproducibility resources

The Python implementation documents or provides the following:

- Python environment and package requirements.
- Data sources and retrieval instructions.
- Variable definitions and transformations.
- Notebook execution instructions.
- Model specifications and estimation samples.
- Random seeds and computational settings, where applicable.
- Expected outputs and known limitations.

The notebook is intended to allow reviewers to inspect the analytical workflow, examine the code, and reproduce the reported outputs subject to data availability and documented dependencies.

---

# 08. REPOSITORY STRUCTURE

```text
yale-public-finance-research/
│
├── README.md
│
├── Python_implementation/
│   ├── yale_predoc.ipynb
│   ├── review.html
│   └── samplecode.pdf
│
├── docs/
│   └── Yale_Public_Finance_Writing_Sample.pdf
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── README.md
│
├── outputs/
│   ├── tables/
│   ├── figures/
│   ├── model_summaries.txt
│   └── run_log.json
│
├── src/
│   └── supporting_python_modules/
│
├── documentation/
│   ├── research_methodology.md
│   ├── data_sources.md
│   └── reproducibility.md
│
├── requirements.txt
│
└── LICENSE
```

*This structure represents the intended organization. Ensure that the published repository contains the actual files at the paths used in the README.*

---

# 09. RESEARCH LIMITATIONS

The empirical analysis recognizes several methodological considerations:

- Uneven data availability across countries and years.
- Missing observations in important fiscal and financial indicators.
- Differences in country-specific economic structures.
- Potential endogeneity and reverse causality.
- Sensitivity to estimation sample composition.
- Dependence of results on model specifications.

These considerations are taken into account when interpreting the estimates and discussing their implications.

In particular, fixed-effects estimation alone does not resolve all potential endogeneity concerns. The findings should therefore be interpreted as conditional empirical relationships rather than definitive causal effects.

---

# 10. RESEARCH INTERESTS

My broader academic and professional research interests include:

- Public Finance and Fiscal Policy.
- Financial Regulation and Financial Development.
- Public Debt and Domestic Credit Markets.
- Development Economics.
- Applied Econometrics and Panel Data.
- Financial Institutions and Economic Growth.
- Quantitative Research and Statistical Computing.

---

# 11. ABOUT THE RESEARCHER

## Solomon Dejenie

I am a Computer Science and Data Analytics professional with over eight years of experience in computer science instruction, programming, applied statistics, and technical mentoring.

My academic background includes:

- **BSc in Computer Science** — Addis Ababa University.
- **Diploma of Computer Science** — RMIT University.
- **Foundation of Financial Engineering (FFE)** — WorldQuant University.
- **MSc in Financial Engineering Candidate** — WorldQuant University.

My research interests combine computational methods, econometrics, financial engineering, and empirical economic research.

I am particularly interested in applying quantitative and empirical methods to questions involving public finance, financial regulation, and economic development.

---

# 12. PROFESSIONAL PROFILES AND CONTACT

| Platform | Profile |
|---|---|
| GitHub | [Solomon Dejenie](https://github.com/solomon-dejenie) |
| LinkedIn | [Professional Profile](https://www.linkedin.com/in/solomon-dejenie/) |
| Credly | [Financial Engineering Credential](https://www.credly.com/badges/0255460d-39cd-4577-9716-aaca8fd392f2/public_url) |
| Email | [Contact the Researcher](mailto:soldm7@yahoo.com) |

---

# 13. RESEARCH PORTFOLIO STATEMENT

> My objective is to contribute to rigorous empirical research through computational methods, econometric analysis, and transparent, reproducible research practices. This project reflects my interest in understanding the relationship between public financial policy, financial development, and private-sector economic activity.

---

**Prepared for academic review — Yale Tobin Pre-Doctoral Fellowship.**

*The research materials are provided for academic evaluation and methodological transparency. Empirical findings should be interpreted in accordance with the underlying data, estimation samples, model assumptions, and documented research limitations.*

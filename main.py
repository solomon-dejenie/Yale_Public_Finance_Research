
"""
=======================================================================
PUBLIC DEBT, GOVERNMENT INTEREST BURDENS, AND PRIVATE-SECTOR CREDIT
IN SUB-SAHARAN AFRICA, 2000–2023

Yale Pre-Doctoral Fellowship Research and Coding Sample
Research Area: Public Finance and Financial Regulation
Researcher: Solomon Dejenie

Data: World Bank World Development Indicators (WDI)

Methods:
    - Data validation and missingness diagnostics
    - Two-way fixed-effects (TWFE) regression
    - Country-clustered standard errors
    - Independent OLS coefficient verification using numpy.linalg.lstsq
    - Sample sensitivity and winsorization analysis

Run:
    python main.py

Optional:
    python main.py --start-year 2000 --end-year 2023
=======================================================================
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
import time
import warnings

from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

import requests
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

@dataclass
class ResearchConfig:

    project_name: str = (
        "Public Debt and Private-Sector Credit "
        "in Sub-Saharan Africa"
    )

    start_year: int = 2000
    end_year: int = 2023

    region_code: str = "SSF"

    base_url: str = (
        "https://api.worldbank.org/v2"
    )

    output_dir: str = "outputs"

    figures_dir: str = "outputs/figures"
    tables_dir: str = "outputs/tables"
    diagnostics_dir: str = "outputs/diagnostics"
    logs_dir: str = "outputs/logs"

    timeout: int = 60

    winsor_lower: float = 0.01
    winsor_upper: float = 0.99

    min_country_years: int = 10

    @property
    def indicators(self) -> dict[str, str]:

        return {
            "private_credit_gdp":
                "FS.AST.PRVT.GD.ZS",

            "central_gov_debt_gdp":
                "GC.DOD.TOTL.GD.ZS",

            "interest_payments_revenue":
                "GC.XPN.INTP.RV.ZS",

            "gdp_growth":
                "NY.GDP.MKTP.KD.ZG",

            "inflation":
                "FP.CPI.TOTL.ZG",

            "tax_revenue_gdp":
                "GC.TAX.TOTL.GD.ZS",
        }


CFG = ResearchConfig()


# ============================================================
# 2. DIRECTORY AND LOGGING CONFIGURATION
# ============================================================

def create_project_directories() -> None:

    directories = [
        CFG.figures_dir,
        CFG.tables_dir,
        CFG.diagnostics_dir,
        CFG.logs_dir,
    ]

    for directory in directories:

        Path(directory).mkdir(
            parents=True,
            exist_ok=True
        )


def configure_logging() -> None:

    create_project_directories()

    logging.basicConfig(
        level=logging.INFO,

        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(message)s"
        ),

        handlers=[
            logging.FileHandler(
                Path(CFG.logs_dir)
                / "research_run.log",
                encoding="utf-8"
            ),

            logging.StreamHandler(sys.stdout),
        ],

        force=True,
    )


LOG = logging.getLogger(__name__)


# ============================================================
# 3. WORLD BANK API SESSION
# ============================================================

def create_api_session() -> requests.Session:

    session = requests.Session()

    retry_strategy = Retry(
        total=5,
        connect=5,
        read=5,
        backoff_factor=1.5,

        status_forcelist=[
            429,
            500,
            502,
            503,
            504,
        ],

        allowed_methods=["GET"],
    )

    adapter = HTTPAdapter(
        max_retries=retry_strategy
    )

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    session.headers.update({
        "User-Agent":
            "Yale-Public-Finance-Research/1.0"
    })

    return session


SESSION = create_api_session()


# ============================================================
# 4. WORLD BANK API RETRIEVAL
# ============================================================

def world_bank_get(
    endpoint: str,
    params: dict[str, Any] | None = None
) -> list[dict[str, Any]]:

    if params is None:
        params = {}

    params = {
        **params,
        "format": "json",
        "per_page": 20000,
    }

    url = f"{CFG.base_url}/{endpoint}"

    response = SESSION.get(
        url,
        params=params,
        timeout=CFG.timeout
    )

    response.raise_for_status()

    payload = response.json()

    if not isinstance(payload, list):

        raise ValueError(
            f"Unexpected World Bank response: {url}"
        )

    if len(payload) < 2 or payload[1] is None:

        return []

    metadata = payload[0]
    records = payload[1]

    if not isinstance(metadata, dict):

        raise ValueError(
            "World Bank API returned invalid metadata."
        )

    total_pages = int(
        metadata.get("pages", 1)
    )

    results = list(records)

    for page in range(2, total_pages + 1):

        page_params = {
            **params,
            "page": page,
        }

        page_response = SESSION.get(
            url,
            params=page_params,
            timeout=CFG.timeout
        )

        page_response.raise_for_status()

        page_payload = page_response.json()

        if (
            isinstance(page_payload, list)
            and len(page_payload) > 1
            and page_payload[1] is not None
        ):

            results.extend(page_payload[1])

    return results


# ============================================================
# 5. IDENTIFY SUB-SAHARAN AFRICAN ECONOMIES
# ============================================================

def get_ssa_countries() -> pd.DataFrame:

    LOG.info(
        "Retrieving Sub-Saharan African country list..."
    )

    records = world_bank_get(
        "country",
        params={
            "region": CFG.region_code
        }
    )

    countries = []

    for record in records:

        iso3 = record.get(
            "id"
        )

        name = record.get(
            "name"
        )

        region = record.get(
            "region", {}
        )

        income = record.get(
            "incomeLevel", {}
        )

        if (
            iso3
            and name
            and region.get("id") == CFG.region_code
        ):

            countries.append({
                "iso3": iso3,
                "economy": name,
                "income_level": income.get("value"),
            })

    country_df = pd.DataFrame(countries)

    if country_df.empty:

        raise RuntimeError(
            "No Sub-Saharan African countries "
            "were returned by the World Bank API."
        )

    country_df = (
        country_df
        .drop_duplicates(subset=["iso3"])
        .sort_values("economy")
        .reset_index(drop=True)
    )

    LOG.info(
        "Retrieved %s economies.",
        len(country_df)
    )

    return country_df


# ============================================================
# 6. RETRIEVE INDICATOR DATA
# ============================================================

def fetch_indicator(
    indicator_name: str,
    indicator_code: str,
    valid_countries: set[str]
) -> pd.DataFrame:

    LOG.info(
        "Downloading %s (%s)...",
        indicator_name,
        indicator_code
    )

    endpoint = (
        f"country/all/indicator/{indicator_code}"
    )

    records = world_bank_get(
        endpoint,
        params={
            "date":
                f"{CFG.start_year}:{CFG.end_year}"
        }
    )

    observations = []

    for record in records:

        iso3 = record.get(
            "countryiso3code"
        )

        if iso3 not in valid_countries:
            continue

        year = record.get(
            "date"
        )

        value = record.get(
            "value"
        )

        if year is None:
            continue

        try:

            observations.append({
                "iso3": iso3,
                "year": int(year),
                indicator_name: (
                    np.nan
                    if value is None
                    else float(value)
                )
            })

        except (ValueError, TypeError):

            continue

    result = pd.DataFrame(observations)

    if result.empty:

        LOG.warning(
            "No observations retrieved for %s.",
            indicator_name
        )

        return pd.DataFrame(
            columns=[
                "iso3",
                "year",
                indicator_name
            ]
        )

    result = result.drop_duplicates(
        subset=["iso3", "year"]
    )

    LOG.info(
        "%s: retrieved %s country-year records.",
        indicator_name,
        len(result)
    )

    return result


# ============================================================
# 7. BUILD THE COUNTRY-YEAR PANEL
# ============================================================

def build_panel() -> pd.DataFrame:

    LOG.info(
        "Building the Sub-Saharan Africa panel..."
    )

    countries = get_ssa_countries()

    valid_countries = set(
        countries["iso3"]
    )

    years = pd.DataFrame({
        "year": range(
            CFG.start_year,
            CFG.end_year + 1
        )
    })

    panel = (
        countries[["iso3", "economy"]]
        .assign(_key=1)
        .merge(
            years.assign(_key=1),
            on="_key"
        )
        .drop(columns="_key")
    )

    for name, code in CFG.indicators.items():

        indicator_df = fetch_indicator(
            name,
            code,
            valid_countries
        )

        panel = panel.merge(
            indicator_df,
            on=["iso3", "year"],
            how="left",
            validate="one_to_one"
        )

    panel = panel.sort_values(
        ["iso3", "year"]
    ).reset_index(drop=True)

    if panel.duplicated(
        subset=["iso3", "year"]
    ).any():

        raise ValueError(
            "Duplicate country-year observations detected."
        )

    panel.to_csv(
        Path(CFG.output_dir)
        / "wdi_ssa_raw_panel.csv",
        index=False
    )

    LOG.info(
        "Panel created: %s observations, %s countries.",
        len(panel),
        panel["iso3"].nunique()
    )

    return panel


# ============================================================
# 8. DATA QUALITY AND COVERAGE DIAGNOSTICS
# ============================================================

def validate_and_quality(
    df: pd.DataFrame
) -> dict[str, Any]:

    LOG.info(
        "Running data-quality diagnostics..."
    )

    indicators = list(
        CFG.indicators.keys()
    )

    coverage = (
        df[indicators]
        .notna()
        .mean()
        .mul(100)
        .rename("coverage_percent")
        .reset_index()
        .rename(
            columns={"index": "indicator"}
        )
    )

    coverage.to_csv(
        Path(CFG.tables_dir)
        / "indicator_coverage.csv",
        index=False
    )

    missingness = (
        df[indicators]
        .isna()
        .sum()
        .rename("missing_observations")
        .reset_index()
        .rename(
            columns={"index": "indicator"}
        )
    )

    missingness["missing_percent"] = (
        missingness["missing_observations"]
        / len(df)
        * 100
    )

    missingness.to_csv(
        Path(CFG.tables_dir)
        / "missingness_summary.csv",
        index=False
    )

    diagnostics = {

        "project": CFG.project_name,

        "start_year": CFG.start_year,

        "end_year": CFG.end_year,

        "n_rows": int(len(df)),

        "n_countries": int(
            df["iso3"].nunique()
        ),

        "n_years": int(
            df["year"].nunique()
        ),

        "n_duplicate_country_years": int(
            df.duplicated(
                ["iso3", "year"]
            ).sum()
        ),

        "indicator_coverage_percent": {
            row["indicator"]:
                round(
                    float(row["coverage_percent"]),
                    2
                )
            for _, row in coverage.iterrows()
        },

        "missing_observations": {
            row["indicator"]:
                int(row["missing_observations"])
            for _, row in missingness.iterrows()
        },

    }

    with open(
        Path(CFG.diagnostics_dir)
        / "data_diagnostics.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            diagnostics,
            file,
            indent=4
        )

    LOG.info(
        "Data-quality diagnostics saved."
    )

    return diagnostics


# ============================================================
# 9. DESCRIPTIVE STATISTICS
# ============================================================

def descriptive_statistics(
    df: pd.DataFrame
) -> pd.DataFrame:

    variables = list(
        CFG.indicators.keys()
    )

    stats = (
        df[variables]
        .describe()
        .T
        .reset_index()
        .rename(
            columns={"index": "variable"}
        )
    )

    stats.to_csv(
        Path(CFG.tables_dir)
        / "descriptive_statistics.csv",
        index=False
    )

    return stats


# ============================================================
# 10. VISUALIZATIONS
# ============================================================

def plot_indicator_coverage(
    df: pd.DataFrame
) -> None:

    variables = list(
        CFG.indicators.keys()
    )

    coverage = (
        df[variables]
        .notna()
        .mean()
        .mul(100)
        .sort_values()
    )

    fig, ax = plt.subplots(
        figsize=(10, 6)
    )

    coverage.plot(
        kind="barh",
        ax=ax
    )

    ax.set_title(
        "World Bank Indicator Coverage: "
        "Sub-Saharan Africa"
    )

    ax.set_xlabel(
        "Available observations (%)"
    )

    ax.set_ylabel(
        "Indicator"
    )

    ax.set_xlim(0, 100)

    ax.grid(
        axis="x",
        alpha=0.25
    )

    fig.tight_layout()

    fig.savefig(
        Path(CFG.figures_dir)
        / "indicator_coverage.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def plot_private_credit_trend(
    df: pd.DataFrame
) -> None:

    annual = (
        df.groupby("year")[
            "private_credit_gdp"
        ]
        .mean()
        .dropna()
    )

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    ax.plot(
        annual.index,
        annual.values,
        marker="o",
        linewidth=2
    )

    ax.set_title(
        "Average Domestic Private-Sector Credit "
        "in Sub-Saharan Africa"
    )

    ax.set_xlabel("Year")

    ax.set_ylabel(
        "Domestic credit to private sector (% GDP)"
    )

    ax.grid(alpha=0.25)

    fig.tight_layout()

    fig.savefig(
        Path(CFG.figures_dir)
        / "private_credit_trend.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


def plot_debt_credit_relationship(
    df: pd.DataFrame
) -> None:

    sample = df[
        [
            "central_gov_debt_gdp",
            "private_credit_gdp"
        ]
    ].dropna()

    if len(sample) < 3:
        return

    fig, ax = plt.subplots(
        figsize=(8, 6)
    )

    ax.scatter(
        sample["central_gov_debt_gdp"],
        sample["private_credit_gdp"],
        alpha=0.45
    )

    ax.set_title(
        "Government Debt and Private-Sector Credit"
    )

    ax.set_xlabel(
        "Central-government debt measure"
    )

    ax.set_ylabel(
        "Private-sector credit (% GDP)"
    )

    ax.grid(alpha=0.25)

    fig.tight_layout()

    fig.savefig(
        Path(CFG.figures_dir)
        / "debt_credit_scatter.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)


# ============================================================
# 11. MODEL SPECIFICATIONS
# ============================================================

CONTROLS = [
    "gdp_growth",
    "inflation",
    "tax_revenue_gdp"
]

MODELS = {

    "Model_A_Debt": [
        "central_gov_debt_gdp"
    ],

    "Model_B_Interest": [
        "interest_payments_revenue"
    ],

    "Model_C_Combined": [
        "central_gov_debt_gdp",
        "interest_payments_revenue"
    ],

}


# ============================================================
# 12. PREPARE MODEL DATA
# ============================================================

def prepare_model_sample(
    df: pd.DataFrame,
    regressors: list[str]
) -> pd.DataFrame:

    required = [
        "private_credit_gdp",
        *regressors,
        *CONTROLS,
        "iso3",
        "year"
    ]

    sample = (
        df[required]
        .replace(
            [np.inf, -np.inf],
            np.nan
        )
        .dropna()
        .copy()
    )

    sample["iso3"] = (
        sample["iso3"].astype(str)
    )

    sample["year"] = (
        sample["year"].astype(int)
    )

    return sample


# ============================================================
# 13. TWO-WAY FIXED-EFFECTS ESTIMATION
# ============================================================

def fit_twfe(
    sample: pd.DataFrame,
    regressors: list[str],
    model_name: str
):

    if sample.empty:

        LOG.warning(
            "%s has no complete observations.",
            model_name
        )

        return None

    if sample["iso3"].nunique() < 2:

        LOG.warning(
            "%s has fewer than two country clusters.",
            model_name
        )

        return None

    formula = (
        "private_credit_gdp ~ "
        + " + ".join(
            regressors + CONTROLS
        )
        + " + C(iso3) + C(year)"
    )

    LOG.info(
        "Estimating %s using %s observations.",
        model_name,
        len(sample)
    )

    model = smf.ols(
        formula=formula,
        data=sample
    )

    with warnings.catch_warnings():

        warnings.simplefilter("ignore")

        result = model.fit(
            cov_type="cluster",
            cov_kwds={
                "groups": sample["iso3"]
            }
        )

    return result


# ============================================================
# 14. INDEPENDENT NUMERICAL VERIFICATION
# ============================================================

def independent_twfe_check(
    sample: pd.DataFrame,
    regressors: list[str],
    statsmodels_result
) -> dict[str, Any]:

    """
    Independently reconstruct the TWFE design matrix using:

        - Explicit country fixed-effect dummies
        - Explicit year fixed-effect dummies
        - numpy.linalg.lstsq

    The regression coefficient estimates for the
    substantive regressors are compared with statsmodels.

    This validates numerical reproduction of point estimates.
    It does not validate standard errors or causal identification.
    """

    if sample.empty or statsmodels_result is None:

        return {
            "status": "NOT_RUN"
        }

    variables = [
        *regressors,
        *CONTROLS
    ]

    X = sample[variables].astype(float)

    country_dummies = pd.get_dummies(
        sample["iso3"],
        prefix="country",
        drop_first=True,
        dtype=float
    )

    year_dummies = pd.get_dummies(
        sample["year"].astype(str),
        prefix="year",
        drop_first=True,
        dtype=float
    )

    X = pd.concat(
        [
            X.reset_index(drop=True),
            country_dummies.reset_index(drop=True),
            year_dummies.reset_index(drop=True)
        ],
        axis=1
    )

    X.insert(
        0,
        "const",
        1.0
    )

    y = sample[
        "private_credit_gdp"
    ].to_numpy(dtype=float)

    X_array = X.to_numpy(dtype=float)

    beta, residuals, rank, singular_values = (
        np.linalg.lstsq(
            X_array,
            y,
            rcond=None
        )
    )

    independent_coefficients = dict(
        zip(
            X.columns,
            beta
        )
    )

    comparisons = []

    for variable in variables:

        statsmodels_beta = float(
            statsmodels_result.params[variable]
        )

        independent_beta = float(
            independent_coefficients[variable]
        )

        difference = abs(
            statsmodels_beta - independent_beta
        )

        comparisons.append({

            "variable": variable,

            "statsmodels_coefficient":
                statsmodels_beta,

            "numpy_lstsq_coefficient":
                independent_beta,

            "absolute_difference":
                difference,

            "verified": bool(
                np.isclose(
                    statsmodels_beta,
                    independent_beta,
                    rtol=1e-6,
                    atol=1e-8
                )
            )

        })

    return {

        "status": "COMPLETED",

        "n_observations": int(len(y)),

        "n_design_columns": int(
            X_array.shape[1]
        ),

        "matrix_rank": int(rank),

        "full_column_rank": bool(
            rank == X_array.shape[1]
        ),

        "comparisons": comparisons,

    }


# ============================================================
# 15. EXTRACT REGRESSION RESULTS
# ============================================================

def extract_model_results(
    result,
    model_name: str,
    regressors: list[str],
    sample: pd.DataFrame
) -> list[dict[str, Any]]:

    records = []

    for variable in regressors:

        records.append({

            "model": model_name,

            "variable": variable,

            "coefficient": float(
                result.params[variable]
            ),

            "standard_error": float(
                result.bse[variable]
            ),

            "t_statistic": float(
                result.tvalues[variable]
            ),

            "p_value": float(
                result.pvalues[variable]
            ),

            "confidence_interval_lower": float(
                result.conf_int().loc[variable, 0]
            ),

            "confidence_interval_upper": float(
                result.conf_int().loc[variable, 1]
            ),

            "n_observations": int(
                result.nobs
            ),

            "n_countries": int(
                sample["iso3"].nunique()
            ),

            "r_squared": float(
                result.rsquared
            ),

            "adjusted_r_squared": float(
                result.rsquared_adj
            ),

        })

    return records


# ============================================================
# 16. RUN ALL PRINCIPAL MODELS
# ============================================================

def run_principal_models(
    df: pd.DataFrame
):

    coefficient_records = []
    sample_records = []
    validation_records = []

    summaries = []

    for model_name, regressors in MODELS.items():

        sample = prepare_model_sample(
            df,
            regressors
        )

        sample_records.append({

            "model": model_name,

            "n_observations": len(sample),

            "n_countries": (
                sample["iso3"].nunique()
                if not sample.empty
                else 0
            ),

            "n_years": (
                sample["year"].nunique()
                if not sample.empty
                else 0
            ),

        })

        result = fit_twfe(
            sample,
            regressors,
            model_name
        )

        if result is None:
            continue

        coefficient_records.extend(
            extract_model_results(
                result,
                model_name,
                regressors,
                sample
            )
        )

        validation = independent_twfe_check(
            sample,
            regressors,
            result
        )

        if validation["status"] == "COMPLETED":

            for comparison in validation["comparisons"]:

                validation_records.append({

                    "model": model_name,

                    **comparison

                })

        summaries.append(
            f"\n\n{'=' * 75}\n"
            f"{model_name}\n"
            f"{'=' * 75}\n"
            f"{result.summary()}\n"
        )

    coefficients = pd.DataFrame(
        coefficient_records
    )

    samples = pd.DataFrame(
        sample_records
    )

    validations = pd.DataFrame(
        validation_records
    )

    coefficients.to_csv(
        Path(CFG.tables_dir)
        / "twfe_coefficients.csv",
        index=False
    )

    samples.to_csv(
        Path(CFG.tables_dir)
        / "model_sample_sizes.csv",
        index=False
    )

    validations.to_csv(
        Path(CFG.tables_dir)
        / "independent_twfe_validation.csv",
        index=False
    )

    with open(
        Path(CFG.output_dir)
        / "twfe_model_summaries.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "\n".join(summaries)
        )

    return coefficients, samples, validations


# ============================================================
# 17. MODEL SAMPLE SENSITIVITY
# ============================================================

def winsorize_series(
    series: pd.Series
) -> pd.Series:

    lower = series.quantile(
        CFG.winsor_lower
    )

    upper = series.quantile(
        CFG.winsor_upper
    )

    return series.clip(
        lower=lower,
        upper=upper
    )


def run_sensitivity_analysis(
    df: pd.DataFrame
) -> pd.DataFrame:

    LOG.info(
        "Running Model A sensitivity analysis..."
    )

    regressors = [
        "central_gov_debt_gdp"
    ]

    sample = prepare_model_sample(
        df,
        regressors
    )

    if sample.empty:

        return pd.DataFrame()

    country_counts = (
        sample.groupby("iso3")
        .size()
    )

    eligible_countries = (
        country_counts[
            country_counts >= CFG.min_country_years
        ].index
    )

    restricted = sample[
        sample["iso3"].isin(
            eligible_countries
        )
    ].copy()

    if restricted.empty:

        LOG.warning(
            "No countries meet the minimum observation requirement."
        )

        return pd.DataFrame()

    records = []

    specifications = {

        "Baseline complete-case sample":
            sample.copy(),

        "Countries with minimum observations":
            restricted.copy(),

    }

    winsorized = restricted.copy()

    for variable in [
        "private_credit_gdp",
        "central_gov_debt_gdp"
    ]:

        winsorized[variable] = winsorize_series(
            winsorized[variable]
        )

    specifications[
        "Restricted sample with 1st/99th percentile winsorization"
    ] = winsorized

    for name, model_sample in specifications.items():

        result = fit_twfe(
            model_sample,
            regressors,
            name
        )

        if result is None:
            continue

        records.append({

            "specification": name,

            "coefficient": float(
                result.params[
                    "central_gov_debt_gdp"
                ]
            ),

            "standard_error": float(
                result.bse[
                    "central_gov_debt_gdp"
                ]
            ),

            "p_value": float(
                result.pvalues[
                    "central_gov_debt_gdp"
                ]
            ),

            "n_observations": int(
                result.nobs
            ),

            "n_countries": int(
                model_sample["iso3"].nunique()
            ),

            "r_squared": float(
                result.rsquared
            ),

        })

    output = pd.DataFrame(records)

    output.to_csv(
        Path(CFG.tables_dir)
        / "robustness_sensitivity.csv",
        index=False
    )

    return output


# ============================================================
# 18. RUN METADATA
# ============================================================

def save_run_metadata(
    df: pd.DataFrame
) -> None:

    metadata = {

        "project": CFG.project_name,

        "researcher": "Solomon Dejenie",

        "research_area":
            "Public Finance and Financial Regulation",

        "period": {
            "start": CFG.start_year,
            "end": CFG.end_year
        },

        "geographic_coverage":
            "Sub-Saharan Africa",

        "source":
            "World Bank World Development Indicators",

        "indicator_codes":
            CFG.indicators,

        "n_observations": int(len(df)),

        "n_countries": int(
            df["iso3"].nunique()
        ),

        "n_years": int(
            df["year"].nunique()
        ),

        "estimation_method":
            "Two-way fixed-effects OLS",

        "standard_errors":
            "Country-clustered",

        "independent_verification":
            "numpy.linalg.lstsq",

        "limitations": [

            "Uneven indicator coverage",

            "Model-specific complete-case samples",

            "Potential endogeneity and reverse causality",

            "Cluster-robust inference may be unreliable "
            "with few country clusters",

            "Numerical verification does not establish "
            "causal validity"

        ]

    }

    with open(
        Path(CFG.output_dir)
        / "run_metadata.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            metadata,
            file,
            indent=4
        )


# ============================================================
# 19. COMMAND-LINE ARGUMENTS
# ============================================================

def parse_arguments():

    parser = argparse.ArgumentParser(
        description=(
            "Reproducible public-finance panel analysis "
            "for Sub-Saharan Africa."
        )
    )

    parser.add_argument(
        "--start-year",
        type=int,
        default=2000
    )

    parser.add_argument(
        "--end-year",
        type=int,
        default=2023
    )

    return parser.parse_args()


# ============================================================
# 20. MAIN RESEARCH PIPELINE
# ============================================================

def main():

    args = parse_arguments()

    if args.start_year > args.end_year:

        raise ValueError(
            "Start year cannot exceed end year."
        )

    CFG.start_year = args.start_year
    CFG.end_year = args.end_year

    configure_logging()

    start_time = time.time()

    LOG.info("=" * 70)

    LOG.info(
        "STARTING PUBLIC FINANCE RESEARCH PIPELINE"
    )

    LOG.info("=" * 70)

    LOG.info(
        "Analysis period: %s–%s",
        CFG.start_year,
        CFG.end_year
    )

    # 1. Retrieve and construct panel
    panel = build_panel()

    # 2. Validate source data
    validate_and_quality(panel)

    # 3. Descriptive statistics
    descriptive_statistics(panel)

    # 4. Figures
    plot_indicator_coverage(panel)

    plot_private_credit_trend(panel)

    plot_debt_credit_relationship(panel)

    # 5. Main econometric models
    coefficients, samples, validations = (
        run_principal_models(panel)
    )

    # 6. Sensitivity analysis
    sensitivity = run_sensitivity_analysis(
        panel
    )

    # 7. Metadata
    save_run_metadata(panel)

    elapsed = time.time() - start_time

    LOG.info("=" * 70)

    LOG.info(
        "RESEARCH PIPELINE COMPLETED"
    )

    LOG.info(
        "Elapsed time: %.2f seconds",
        elapsed
    )

    LOG.info(
        "Output directory: %s",
        CFG.output_dir
    )

    LOG.info("=" * 70)

    print("\nRESEARCH PIPELINE SUMMARY")

    print("-" * 50)

    print(
        f"Countries: {panel['iso3'].nunique()}"
    )

    print(
        f"Observations: {len(panel)}"
    )

    print(
        f"Years: {CFG.start_year}–{CFG.end_year}"
    )

    print(
        f"Estimated coefficient rows: {len(coefficients)}"
    )

    print(
        f"Independent validation rows: {len(validations)}"
    )

    print(
        f"Sensitivity specifications: {len(sensitivity)}"
    )

    print(
        f"Elapsed time: {elapsed:.2f} seconds"
    )

    print(
        "\nResults saved under:",
        Path(CFG.output_dir).resolve()
    )


# ============================================================
# 21. EXECUTION
# ============================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print(
            "\nResearch pipeline interrupted by user."
        )

        sys.exit(130)

    except Exception:

        LOG.exception(
            "Research pipeline failed."
        )

        sys.exit(1)


import numpy as np
import pandas as pd
import statsmodels.api as sm
import patsy
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "outputs" / "wdi_ssa_raw_panel.csv"
OUTPUT = ROOT / "outputs" / "tables"
OUTPUT.mkdir(parents=True, exist_ok=True)

REQUIRED = [
    "private_credit_gdp",
    "central_gov_debt_gdp",
    "interest_payments_revenue",
    "gdp_growth",
    "inflation",
    "tax_revenue_gdp"
]

FORMULAS = {
    "Interest_only": (
        "private_credit_gdp ~ interest_payments_revenue "
        "+ gdp_growth + inflation + tax_revenue_gdp "
        "+ C(iso3) + C(year)"
    ),
    "Debt_and_interest": (
        "private_credit_gdp ~ central_gov_debt_gdp "
        "+ interest_payments_revenue + gdp_growth "
        "+ inflation + tax_revenue_gdp "
        "+ C(iso3) + C(year)"
    )
}


def rademacher_signs(G):
    """Enumerate all 2^G country-level Rademacher sign patterns."""
    ids = np.arange(2**G, dtype=np.uint32)[:, None]
    bits = np.arange(G, dtype=np.uint32)[None, :]

    binary = (ids >> bits) & 1

    # Explicitly generate floating-point -1 and +1.
    signs = np.where(binary == 1, 1.0, -1.0)

    return signs


def cluster_se(X, residuals, groups, j):
    """CR1 country-clustered standard error for coefficient j."""
    n, k = X.shape
    unique = np.unique(groups)
    G = len(unique)

    bread = np.linalg.inv(X.T @ X)
    contributions = []

    for g in unique:
        mask = groups == g
        score = X[mask].T @ residuals[mask]
        contributions.append(score @ bread[:, j])

    correction = (G / (G - 1)) * ((n - 1) / (n - k))

    variance = correction * np.sum(
        np.square(contributions)
    )

    return float(np.sqrt(max(variance, 0)))


def wild_cluster_test(y, X, groups, j):
    """
    Restricted wild cluster bootstrap-t test of H0: beta_j = 0.
    """
    n, k = X.shape
    unique = np.unique(groups)
    G = len(unique)

    if G > 20:
        raise ValueError(
            "Exact enumeration limited to 20 clusters."
        )

    if np.linalg.matrix_rank(X) != k:
        raise ValueError("Design matrix is rank deficient.")

    bread = np.linalg.inv(X.T @ X)

    # Original unrestricted regression
    beta = bread @ X.T @ y
    residuals = y - X @ beta

    observed_se = cluster_se(
        X, residuals, groups, j
    )

    observed_t = beta[j] / observed_se

    # Restricted model: impose coefficient = zero
    Xr = np.delete(X, j, axis=1)

    beta_r = np.linalg.lstsq(
        Xr, y, rcond=None
    )[0]

    fitted_r = Xr @ beta_r
    residuals_r = y - fitted_r

    # Enumerate all Rademacher assignments
    signs = rademacher_signs(G)

    codes, labels = pd.factorize(
        groups, sort=True
    )

    observation_signs = signs[:, codes]

    # Generate bootstrap outcomes
    y_star = (
        fitted_r[None, :]
        + observation_signs * residuals_r[None, :]
    )

    # Re-estimate unrestricted models
    beta_star = (y_star @ X) @ bread

    residuals_star = (
        y_star - beta_star @ X.T
    )

    # Bootstrap clustered standard errors
    influence = []

    for g in range(G):
        mask = codes == g

        scores = (
            residuals_star[:, mask] @ X[mask]
        )

        influence.append(
            scores @ bread[:, j]
        )

    influence = np.column_stack(influence)

    correction = (
        G / (G - 1)
    ) * (
        (n - 1) / (n - k)
    )

    variances = correction * np.sum(
        influence**2, axis=1
    )

    ses = np.sqrt(np.maximum(variances, 0))

    valid = np.isfinite(ses) & (ses > 0)

    bootstrap_t = (
        beta_star[valid, j] / ses[valid]
    )

    exceedances = np.sum(
        np.abs(bootstrap_t)
        >= abs(observed_t) - 1e-12
    )

    p_boot = exceedances / len(bootstrap_t)

    return {
        "coefficient": beta[j],
        "clustered_se": observed_se,
        "observed_t": observed_t,
        "bootstrap_p": p_boot,
        "replications": len(bootstrap_t),
        "tail_exceedances": int(exceedances),
        "clusters": G,
        "observations": n
    }


def main():

    df = pd.read_csv(DATA_FILE)

    # Same complete-case sample for both specifications
    sample = df.dropna(
        subset=REQUIRED
    ).copy()

    groups = sample["iso3"].astype(str).to_numpy()

    results = []

    print("=" * 65)
    print("WILD CLUSTER BOOTSTRAP-t")
    print("=" * 65)

    print("Observations:", len(sample))
    print("Countries:", sample["iso3"].nunique())
    print("Years:", sample["year"].nunique())

    for name, formula in FORMULAS.items():

        y_df, X_df = patsy.dmatrices(
            formula,
            data=sample,
            return_type="dataframe"
        )

        y = np.asarray(y_df).ravel()
        X = np.asarray(X_df)

        names = list(X_df.columns)

        model = sm.OLS(y, X).fit(
            cov_type="cluster",
            cov_kwds={
                "groups": groups,
                "use_correction": True,
                "df_correction": True
            },
            use_t=True
        )

        targets = ["interest_payments_revenue"]

        if name == "Debt_and_interest":
            targets.append("central_gov_debt_gdp")

        print("\nMODEL:", name)

        for variable in targets:

            j = names.index(variable)

            result = wild_cluster_test(
                y, X, groups, j
            )

            # Verify CR1 standard error against Statsmodels
            difference = abs(
                result["clustered_se"] - model.bse[j]
            )

            if difference > 1e-7:
                raise ValueError(
                    "Clustered SE validation failed."
                )

            row = {
                "Model": name,
                "Variable": variable,
                "Coefficient": result["coefficient"],
                "Clustered_SE": result["clustered_se"],
                "Observed_t": result["observed_t"],
                "Conventional_p": model.pvalues[j],
                "Wild_bootstrap_p": result["bootstrap_p"],
                "Bootstrap_draws": result["replications"],
                "Tail_exceedances": result["tail_exceedances"],
                "Countries": result["clusters"],
                "Observations": result["observations"],
                "SE_validation_difference": difference
            }

            results.append(row)

            print("\nVariable:", variable)

            for key, value in row.items():
                print(f"{key}: {value}")

    output = pd.DataFrame(results)

    output_file = (
        OUTPUT / "wild_cluster_bootstrap_results.csv"
    )
    print("\n" + "=" * 65)
    print("FINAL BOOTSTRAP RESULTS")
    print("=" * 65)

    print(output.to_string(index=False))

    output.to_csv(output_file, index=False)

    print("\nSaved:", output_file)


if __name__ == "__main__":
    main()


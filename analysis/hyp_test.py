import argparse
import logging
import pandas as pd
import numpy as np
from scipy import stats

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    filename="hyp_test.log",
    filemode="a"
)
logger = logging.getLogger(__name__)

def load_data(input_csv: str) -> pd.DataFrame:
    df = pd.read_csv(input_csv)
    return df

def compare_subgroups(df: pd.DataFrame, feature: str, detector:str, alpha: float = 0.05):
    subgroups = df[feature].unique().tolist()
    data_by_subgroup = {}
    for sg in subgroups:
        sub_df = df[df[feature] == sg]
        data_by_subgroup[sg] = sub_df['accuracy'].dropna().to_numpy()

    logger.info(f"Evaluating Detector: '{detector}'")

    if len(subgroups) > 2:
        args_for_anova = [data_by_subgroup[sg] for sg in subgroups]
        f_stat, p_value = stats.f_oneway(*args_for_anova)
        logger.info(f"ANOVA result for feature '{feature}': F={f_stat:.4f}, p={p_value:.4e}")
        if p_value < alpha:
            logger.info(f" -> Significant difference detected (p < {alpha}).")
        else:
            logger.info(f" -> No significant difference detected (p ≥ {alpha}).")
    elif len(subgroups) == 2:
        sg1, sg2 = subgroups
        t_stat, p_value = stats.ttest_ind(data_by_subgroup[sg1], data_by_subgroup[sg2], equal_var=False)
        logger.info(f"T-test for feature '{feature}', groups {sg1} vs. {sg2}: t={t_stat:.4f}, p={p_value:.4e}")
        if p_value < alpha:
            logger.info(f" -> Significant difference detected (p < {alpha}).")
        else:
            logger.info(f" -> No significant difference detected (p ≥ {alpha}).")
    else:
        logger.info(f"Feature '{feature}' has only one unique value. No comparison needed.")

def main():
    parser = argparse.ArgumentParser(description="Compare accuracy across subgroups using hypothesis tests.")
    parser.add_argument("--input_csv", required=True, help="CSV file containing the data.")
    parser.add_argument("--feature", required=True, help="Column name to group by (e.g., 'cefr').")
    parser.add_argument("--alpha", type=float, default=0.05, help="Significance level (default = 0.05).")
    parser.add_argument("--detector", type=str, default='detector', help="Name of the detector", required=True)
    args = parser.parse_args()

    df = load_data(args.input_csv)
    compare_subgroups(df, args.feature, args.detector, args.alpha)

if __name__ == "__main__":
    main()

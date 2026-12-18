import json
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.linear_model import LinearRegression
import holoviews as hv

hv.extension('bokeh')

# -------------------
# USING SEABORN BELOW
# -------------------

# Load JSON data
def load_json(file_path):
    """Load JSON data and return the relevant dataframes."""
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    # Extract relevant PK/PD data for analysis
    outcomes = data["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    groups = data["resultsSection"]["participantFlowModule"]["groups"]

    return outcomes, groups

# Prepare data for analysis
def prepare_data(outcomes):
    """Convert JSON PK/PD outcomes to a pandas DataFrame."""
    data = []
    for outcome in outcomes:
        if "groups" in outcome:
            for group in outcome["groups"]:
                group_id = group["id"]
                group_title = group["title"]
                for measurement in outcome.get("classes", [{}])[0].get("categories", [{}])[0].get("measurements", []):
                    data.append({
                        "Outcome": outcome["title"],
                        "Group": group_title,
                        "Value": float(measurement["value"]),
                        "Lower CI": float(measurement.get("lowerLimit", np.nan)),
                        "Upper CI": float(measurement.get("upperLimit", np.nan))
                    })
    return pd.DataFrame(data)

# Descriptive statistics
def descriptive_statistics(df):
    """Generate descriptive statistics for the PK/PD data."""
    print("Descriptive Statistics:\n", df.describe())

    # Visualize distribution
    sns.boxplot(data=df, x="Group", y="Value")
    plt.title("Value Distribution by Group")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Time-series analysis
def time_series_analysis(df):
    """Plot trends over time if available in the dataset."""
    if "Time" in df.columns:
        sns.lineplot(data=df, x="Time", y="Value", hue="Group")
        plt.title("Time-Series Analysis")
        plt.tight_layout()
        plt.show()
    else:
        print("No time-series data available.")

# Regression analysis
def regression_analysis(df):
    """Perform regression analysis for PK/PD variables."""
    if len(df["Value"].unique()) > 1:
        groups = pd.get_dummies(df["Group"])
        X = groups.values
        y = df["Value"].values
        model = LinearRegression()
        model.fit(X, y)
        predictions = model.predict(X)
        print("Regression Coefficients:", model.coef_)

        # Visualize
        plt.scatter(range(len(y)), y, label="Actual")
        plt.plot(range(len(y)), predictions, color='red', label="Predicted")
        plt.legend()
        plt.title("Regression Analysis")
        plt.show()
    else:
        print("Regression analysis not feasible due to lack of variation.")

# Inferential statistics
def inferential_statistics(df):
    """Perform inferential tests like t-test."""
    unique_groups = df["Group"].unique()
    if len(unique_groups) > 1:
        for i in range(len(unique_groups)):
            for j in range(i + 1, len(unique_groups)):
                group1 = df[df["Group"] == unique_groups[i]]["Value"]
                group2 = df[df["Group"] == unique_groups[j]]["Value"]
                t_stat, p_value = stats.ttest_ind(group1, group2, nan_policy='omit')
                print(f"T-test between {unique_groups[i]} and {unique_groups[j]}: t-stat={t_stat:.3f}, p-value={p_value:.3e}")
    else:
        print("Not enough groups for inferential statistics.")

# Main function to run the analysis
def main(file_path):
    """Run the complete analysis pipeline."""
    outcomes, _ = load_json(file_path)
    df = prepare_data(outcomes)

    print("=== Descriptive Statistics ===")
    descriptive_statistics(df)

    print("\n=== Time-Series Analysis ===")
    time_series_analysis(df)

    print("\n=== Regression Analysis ===")
    regression_analysis(df)

    print("\n=== Inferential Statistics ===")
    inferential_statistics(df)




# -------------------
# USING HOLOVIEWS BELOW
# -------------------


# Load JSON data
def load_json(file_path):
    """Load JSON data and return the relevant dataframes."""
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    # Extract relevant PK/PD data for analysis
    outcomes = data["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    groups = data["resultsSection"]["participantFlowModule"]["groups"]

    return outcomes, groups

# Prepare data for analysis
def prepare_data(outcomes):
    """Convert JSON PK/PD outcomes to a pandas DataFrame."""    
    data = []
    for outcome in outcomes:
        if "groups" in outcome:
            for group in outcome["groups"]:
                group_id = group["id"]
                group_title = group["title"]
                for measurement in outcome.get("classes", [{}])[0].get("categories", [{}])[0].get("measurements", []):
                    data.append({
                        "Outcome": outcome["title"],
                        "Group": group_title,
                        "Value": float(measurement["value"]),
                        "Lower CI": float(measurement.get("lowerLimit", np.nan)),
                        "Upper CI": float(measurement.get("upperLimit", np.nan))
                    })
    return pd.DataFrame(data)

# Descriptive statistics
def descriptive_statistics(df):
    """Generate descriptive statistics for the PK/PD data."""
    print("Descriptive Statistics:\n", df.describe())

    # Visualize distribution using HoloViews
    boxplot = hv.BoxWhisker(df, kdims='Group', vdims='Value').opts(
        title="Value Distribution by Group",
        xlabel="Group",
        ylabel="Value",
        width=600,
        height=400
    )
    return boxplot

# Time-series analysis
def time_series_analysis(df):
    """Plot trends over time if available in the dataset."""
    if "Time" in df.columns:
        curves = hv.Curve(df, 'Time', 'Value').opts(
            title="Time-Series Analysis",
            xlabel="Time",
            ylabel="Value",
            width=600,
            height=400,
            tools=['hover']
        )
        return curves
    else:
        print("No time-series data available.")
        return None
    



# Regression analysis
def regression_analysis(df):
    """Perform regression analysis for PK/PD variables."""
    if len(df["Value"].unique()) > 1:
        groups = pd.get_dummies(df["Group"])
        X = groups.values
        y = df["Value"].values
        model = LinearRegression()
        model.fit(X, y)
        predictions = model.predict(X)

        # Visualize using HoloViews
        scatter = hv.Scatter((range(len(y)), y)).opts(
            title="Regression Analysis",
            xlabel="Index",
            ylabel="Actual Values",
            width=600,
            height=400
        )
        line = hv.Curve((range(len(y)), predictions), label='Predicted').opts(color='red')

        combined_plot = scatter * line
        print("Regression Coefficients:", model.coef_)
        return combined_plot
    else:
        print("Regression analysis not feasible due to lack of variation.")

# Inferential statistics
def inferential_statistics(df):
    """Perform inferential tests like t-test."""
    unique_groups = df["Group"].unique()
    if len(unique_groups) > 1:
        for i in range(len(unique_groups)):
            for j in range(i + 1, len(unique_groups)):
                group1 = df[df["Group"] == unique_groups[i]]["Value"]
                group2 = df[df["Group"] == unique_groups[j]]["Value"]
                t_stat, p_value = stats.ttest_ind(group1, group2, nan_policy='omit')
                print(f"T-test between {unique_groups[i]} and {unique_groups[j]}: t-stat={t_stat:.3f}, p-value={p_value:.3e}")
    else:
        print("Not enough groups for inferential statistics.")

# Main function to run the analysis
def main(file_path):
    """Run the complete analysis pipeline."""
    outcomes, _ = load_json(file_path)
    df = prepare_data(outcomes)

    print("=== Descriptive Statistics ===")
    descriptive_statistics(df)

    print("\n=== Time-Series Analysis ===")
    time_series_analysis(df)

    print("\n=== Regression Analysis ===")
    regression_analysis(df)

    print("\n=== Inferential Statistics === ")
    inferential_statistics(df)


# Execute the script
if __name__ == "__main__":
    json_file_path = "NCT03095651.json"
    main(json_file_path)

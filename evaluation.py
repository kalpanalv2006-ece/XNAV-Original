
import numpy as np
import pandas as pd

from pulsar_simulation import generate_pulsar_signal
from signal_processing import process_pulsar_signal
from navigation import estimate_navigation


def evaluate_xnav(samples=1000, period=100):

    noise_levels = [0.05, 0.10, 0.15, 0.20, 0.25,
                    0.30, 0.35, 0.40, 0.45, 0.50]

    results = []

    for noise in noise_levels:

        data = generate_pulsar_signal(
            samples=samples,
            period=period,
            noise_level=noise
        )

        processed_data = process_pulsar_signal(data)

        navigation_result = estimate_navigation(
            processed_data,
            period=period
        )

        score = navigation_result["Correlation_Score"]

        results.append({
            "Noise_Level": noise,
            "Correlation_Score": score,
            "Navigation_Status": navigation_result["Navigation_Status"]
        })

    evaluation_data = pd.DataFrame(results)

    evaluation_data.to_csv(
        "evaluation_results.csv",
        index=False
    )

    print("\n===== XNAV EVALUATION RESULTS =====")
    print(evaluation_data.to_string(index=False))

    print("\nEvaluation completed successfully!")
    print("Results saved to evaluation_results.csv")


if __name__ == "__main__":
    evaluate_xnav()

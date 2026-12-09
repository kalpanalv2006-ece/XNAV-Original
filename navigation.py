
import numpy as np
import pandas as pd


def estimate_navigation(data, period=100):
    time = data["Time"].to_numpy()
    signal = data["Filtered_Signal"].to_numpy()

    # Estimate pulsar phase using correlation
    reference = np.sin(2 * np.pi * time / period)

    correlation = np.correlate(
        signal - np.mean(signal),
        reference - np.mean(reference),
        mode="valid"
    )[0]

    normalized_score = correlation / (
        np.linalg.norm(signal - np.mean(signal))
        * np.linalg.norm(reference - np.mean(reference))
    )

    # Demonstration navigation metric
    phase_score = float(normalized_score)

    result = {
        "Samples": len(time),
        "Estimated_Period": period,
        "Correlation_Score": phase_score,
        "Navigation_Status": (
            "Signal Detected"
            if phase_score > 0.5
            else "Check Signal"
        )
    }

    return result


if __name__ == "__main__":
    data = pd.read_csv("processed_pulsar_signal.csv")

    result = estimate_navigation(data)

    print("\nXNAV Navigation Results")
    print("----------------------")

    for key, value in result.items():
        print(f"{key}: {value}")

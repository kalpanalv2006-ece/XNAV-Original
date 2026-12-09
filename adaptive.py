
import numpy as np
import pandas as pd

from pulsar_simulation import generate_pulsar_signal


def adaptive_signal_processing(data, window_size):

    noisy_signal = data["Noisy_Signal"].to_numpy()

    filtered_signal = np.convolve(
        noisy_signal,
        np.ones(window_size) / window_size,
        mode="same"
    )

    return filtered_signal


def run_adaptive_xnav():

    noise_levels = [
        0.05, 0.10, 0.15, 0.20, 0.25,
        0.30, 0.35, 0.40, 0.45, 0.50
    ]

    results = []

    for noise in noise_levels:

        data = generate_pulsar_signal(
            samples=1000,
            period=100,
            noise_level=noise
        )

        # Select window size based on noise level
        if noise <= 0.15:
            window_size = 3
        elif noise <= 0.30:
            window_size = 5
        else:
            window_size = 7

        filtered_signal = adaptive_signal_processing(
            data,
            window_size
        )

        original_signal = data["Original_Signal"].to_numpy()

        rmse = np.sqrt(
            np.mean(
                (original_signal - filtered_signal) ** 2
            )
        )

        results.append({
            "Noise_Level": noise,
            "Adaptive_Window_Size": window_size,
            "RMSE": rmse
        })

    adaptive_data = pd.DataFrame(results)

    adaptive_data.to_csv(
        "adaptive_results.csv",
        index=False
    )

    print("\n===== XNAV ADAPTIVE FILTER RESULTS =====")
    print(adaptive_data.to_string(index=False))

    print("\nAdaptive processing completed successfully!")
    print("Results saved to adaptive_results.csv")


if __name__ == "__main__":
    run_adaptive_xnav()

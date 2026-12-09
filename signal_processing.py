
import numpy as np
import pandas as pd


def process_pulsar_signal(data):
    noisy_signal = data["Noisy_Signal"].to_numpy()

    # Moving average noise reduction
    window_size = 5

    filtered_signal = np.convolve(
        noisy_signal,
        np.ones(window_size) / window_size,
        mode="same"
    )

    processed_data = data.copy()
    processed_data["Filtered_Signal"] = filtered_signal

    return processed_data


if __name__ == "__main__":
    data = pd.read_csv("pulsar_signal.csv")

    result = process_pulsar_signal(data)

    result.to_csv(
        "processed_pulsar_signal.csv",
        index=False
    )

    print("Signal processing completed successfully!")
    print(result.head())


import numpy as np
import pandas as pd


def generate_pulsar_signal(
    samples=1000,
    period=100,
    noise_level=0.15
):
    time = np.arange(samples)

    # Generate periodic pulsar signal
    signal = np.sin(2 * np.pi * time / period)

    # Add random noise
    noise = np.random.normal(
        0,
        noise_level,
        samples
    )

    noisy_signal = signal + noise

    data = pd.DataFrame({
        "Time": time,
        "Original_Signal": signal,
        "Noise": noise,
        "Noisy_Signal": noisy_signal
    })

    return data


if __name__ == "__main__":
    pulsar_data = generate_pulsar_signal()

    pulsar_data.to_csv(
        "pulsar_signal.csv",
        index=False
    )

    print("Pulsar signal generated successfully!")
    print(pulsar_data.head())

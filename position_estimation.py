
import numpy as np


def estimate_spacecraft_position():

    # Speed of light in km/s
    c = 299792.458

    # Six simulated pulsar direction vectors
    directions = np.array([
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1],
        [-1, 1, 0],
        [0, -1, 1],
        [1, 0, -1]
    ], dtype=float)

    # Normalize direction vectors
    directions = directions / np.linalg.norm(
        directions, axis=1
    )[:, None]

    # Simulated actual spacecraft position (km)
    true_position = np.array([
        1200.0,
        -800.0,
        500.0
    ])

    # Simulated spacecraft clock offset (seconds)
    clock_bias = 2e-6

    # Generate synthetic timing measurements
    rng = np.random.default_rng(42)

    timing_noise = rng.normal(
        0,
        1e-7,
        len(directions)
    )

    measurements = (
        -directions @ true_position / c
        + clock_bias
        + timing_noise
    )

    # Build least-squares estimation matrix
    A = np.column_stack([
        -directions / c,
        np.ones(len(directions))
    ])

    # Estimate position and clock bias
    solution, residuals, rank, singular = (
        np.linalg.lstsq(A, measurements, rcond=None)
    )

    estimated_position = solution[:3]
    estimated_clock_bias = solution[3]

    # Calculate position error
    position_error = np.linalg.norm(
        estimated_position - true_position
    )

    return {
        "True_Position_km": true_position,
        "Estimated_Position_km": estimated_position,
        "Position_Error_km": position_error,
        "Clock_Bias_seconds": estimated_clock_bias
    }


if __name__ == "__main__":

    result = estimate_spacecraft_position()

    print("\n===== XNAV 3D POSITION ESTIMATION =====")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nPosition estimation completed!")

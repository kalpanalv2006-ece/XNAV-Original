
from pulsar_simulation import generate_pulsar_signal
from signal_processing import process_pulsar_signal
from navigation import estimate_navigation
from position_estimation import estimate_spacecraft_position
from evaluation import evaluate_xnav
from adaptive import run_adaptive_xnav


def run_xnav():

    print("\n==========================================")
    print("       XNAV SPACE NAVIGATION SYSTEM")
    print("==========================================")

    # ----------------------------------
    # 1. PULSAR SIGNAL GENERATION
    # ----------------------------------

    print("\n[1/6] Generating Pulsar Signal...")

    pulsar_data = generate_pulsar_signal(
        samples=1000,
        period=100,
        noise_level=0.15
    )

    pulsar_data.to_csv(
        "pulsar_signal.csv",
        index=False
    )

    print("Pulsar signal generated successfully!")


    # ----------------------------------
    # 2. SIGNAL PROCESSING
    # ----------------------------------

    print("\n[2/6] Processing Pulsar Signal...")

    processed_data = process_pulsar_signal(
        pulsar_data
    )

    processed_data.to_csv(
        "processed_pulsar_signal.csv",
        index=False
    )

    print("Signal processing completed!")


    # ----------------------------------
    # 3. NAVIGATION ANALYSIS
    # ----------------------------------

    print("\n[3/6] Performing Navigation Analysis...")

    navigation_result = estimate_navigation(
        processed_data,
        period=100
    )

    print("\nNAVIGATION RESULTS")

    for key, value in navigation_result.items():
        print(f"{key}: {value}")


    # ----------------------------------
    # 4. 3D POSITION ESTIMATION
    # ----------------------------------

    print("\n[4/6] Estimating Spacecraft Position...")

    position_result = estimate_spacecraft_position()

    print("\nPOSITION ESTIMATION RESULTS")

    for key, value in position_result.items():
        print(f"{key}: {value}")


    # ----------------------------------
    # 5. PERFORMANCE EVALUATION
    # ----------------------------------

    print("\n[5/6] Evaluating Signal Performance...")

    evaluate_xnav()

    print("Evaluation module completed!")


    # ----------------------------------
    # 6. ADAPTIVE FILTERING
    # ----------------------------------

    print("\n[6/6] Running Adaptive Filtering...")

    run_adaptive_xnav()

    print("Adaptive filtering completed!")


    # ----------------------------------
    # FINAL STATUS
    # ----------------------------------

    print("\n==========================================")
    print("       XNAV SIMULATION COMPLETED")
    print("==========================================")

    print("\nGenerated Files:")
    print("1. pulsar_signal.csv")
    print("2. processed_pulsar_signal.csv")
    print("3. evaluation_results.csv")
    print("4. adaptive_results.csv")

    print("\nAll XNAV modules executed successfully!")


if __name__ == "__main__":
    run_xnav()

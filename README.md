
# XNAV Original
### X-ray Pulsar-Based Spacecraft Navigation Simulation

## Project Overview
XNAV Original is a Python-based educational simulation project that demonstrates the basic concepts of X-ray pulsar signal processing and spacecraft navigation.

The project generates synthetic pulsar signals, filters noise, analyzes signal correlation, and estimates spacecraft position using a simplified mathematical model.

## Features
- Synthetic pulsar signal generation
- Moving Average signal filtering
- Pulsar signal correlation analysis
- 3D spacecraft position estimation
- Noise-level performance evaluation
- Adaptive filtering based on noise levels
- Interactive Streamlit dashboard
- CSV-based result storage and visualization

## Technologies Used
- Python
- NumPy
- Pandas
- Streamlit
- Plotly

## Project Structure
```text
XNAV_Original/
│
├── adaptive.py
├── dashboard.py
├── evaluation.py
├── main.py
├── navigation.py
├── position_estimation.py
├── pulsar_simulation.py
├── signal_processing.py
├── requirements.txt
│
└── Generated CSV Results
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project folder:

```bash
cd XNAV_Original
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

### Run the integrated Python program

```bash
python main.py
```

### Launch the interactive dashboard

```bash
streamlit run dashboard.py
```

## Project Modules
- `pulsar_simulation.py` – Generates synthetic pulsar signals.
- `signal_processing.py` – Filters noisy signals using a moving average.
- `navigation.py` – Performs correlation-based signal detection.
- `position_estimation.py` – Demonstrates simplified 3D position estimation.
- `adaptive.py` – Applies adaptive filtering based on noise levels.
- `evaluation.py` – Evaluates performance under different noise conditions.
- `main.py` – Integrates all project modules.
- `dashboard.py` – Displays interactive simulation results.

## Disclaimer
This is an educational simulation using synthetic pulsar signals and simplified mathematical models. It is not an operational spacecraft navigation system and does not use real astronomical pulsar data.

## Author
Kalpana Lakshmikanthan

Electronics and Communication Engineering

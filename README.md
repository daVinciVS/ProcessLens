# ProcessLens

ProcessLens is a Python-based process mining and business process analysis tool that analyzes event log data, detects bottlenecks and anomalies, and generates prioritised operational improvement recommendations.

It is built for local execution and portfolio-ready GitHub presentation, using simulated event log data to demonstrate process discovery, cycle-time analysis, bottleneck detection, anomaly flagging, and automated reporting.

---

## Repository Description

ProcessLens helps transform raw event log data into actionable process improvement insights through bottleneck analysis, anomaly detection, and automated health reporting.

---

## Business Context

Operational teams often know that delays exist, but not exactly where they occur, how severe they are, or which issues should be addressed first. ProcessLens helps solve that problem by turning event-level operational data into a structured process analysis workflow. [web:179][web:225]

This project is useful for scenarios such as:

- Delivery operations
- Logistics workflows
- Internal service operations
- Order fulfilment analysis
- Process improvement and audit projects

---

## Features

- Event log ingestion and preprocessing
- Process flow graph generation with NetworkX
- Cycle-time distribution analysis per activity
- Bottleneck scoring using duration and frequency
- Anomaly detection for unusually delayed cases
- Automated Process Health Report generation
- Simulated food delivery event log dataset for testing

---

## Visual Outputs

### Process Flow Graph

Shows how cases move from one activity to the next across the simulated workflow.

![Process Flow Graph](./reports/process_flow.png)

### Cycle Time Distribution

Displays duration variation by activity to highlight where time dispersion and long-running steps occur.

![Cycle Time Distribution](./reports/cycle_time_dist.png)

### Bottleneck Heatmap

Ranks activities based on composite bottleneck severity using mean duration, frequency, and P95 duration.

![Bottleneck Heatmap](./reports/bottleneck_heatmap.png)

### Anomaly Detection

Highlights cases with unusually high total duration compared with the normal case population.

![Anomaly Scatter](./reports/anomaly_scatter.png)

---

## Tech Stack

- Python
- Pandas
- NumPy
- NetworkX
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook

---

## Project Structure

```text
ProcessLens/
├── data/
│   └── event_log.csv
├── notebooks/
│   └── process_lens_skeleton.ipynb
├── reports/
│   ├── process_flow.png
│   ├── cycle_time_dist.png
│   ├── bottleneck_heatmap.png
│   ├── anomaly_scatter.png
│   └── process_health_report.md
├── src/
│   ├── __init__.py
│   ├── graph_builder.py
│   ├── cycle_time.py
│   ├── bottleneck.py
│   ├── anomaly.py
│   └── report_generator.py
├── generate_event_log.py
├── requirements.txt
└── README.md
```

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/daVinciVS/ProcessLens.git
cd ProcessLens
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Generate the demo dataset

```bash
python generate_event_log.py
```

### 4. Open the notebook

Open the notebook below and run all cells from top to bottom:

```text
notebooks/process_lens_skeleton.ipynb
```

---

## Dataset

The included simulated dataset represents a food delivery operations workflow with the following activities:

- Order Placed
- Payment Authorized
- Order Packed
- Driver Assigned
- Out For Delivery
- Delivered

The simulation deliberately includes:

- Process bottlenecks
- Slow fulfilment stages
- Outlier delivery cases
- Failed cases for anomaly visibility

This makes the output more useful for demonstrating process mining and operational diagnosis. [web:92][web:94][web:96]

---

## Expected Outputs

After running the notebook, ProcessLens generates the following outputs inside the `reports/` folder:

- `process_flow.png`
- `cycle_time_dist.png`
- `bottleneck_heatmap.png`
- `anomaly_scatter.png`
- `process_health_report.md`

These outputs provide both visual and written summaries of process performance.

---

## Key Insights Generated

ProcessLens is designed to answer practical business questions such as:

- Which activity is the biggest bottleneck?
- Which step has the highest cycle time?
- Which cases are abnormally slow?
- What should operations teams improve first?
- Which issues deserve immediate intervention versus monitoring?

---

## Notes

- This project runs locally and does not require deployment.
- The event log is simulated for demonstration purposes.
- Absolute local paths may need adjustment depending on your machine setup.
- If Jupyter cannot import from `src`, add the project root to `sys.path` inside the notebook.

---

## License

This project is intended for educational, portfolio, and demonstration use.

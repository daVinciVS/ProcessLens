import random
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(r"D:\MOST IMPORTANT\ProcessLens\data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

DATA_PATH = DATA_DIR / "event_log.csv"


def simulate_event_log(
    n_cases: int = 500,
    start_date: str = "2025-01-01",
    random_seed: int = 42,
) -> pd.DataFrame:
    random.seed(random_seed)
    np.random.seed(random_seed)

    activities = [
        "Order Placed",
        "Payment Authorized",
        "Order Packed",
        "Driver Assigned",
        "Out For Delivery",
        "Delivered",
    ]

    resources_by_activity = {
        "Order Placed": ["web_portal", "mobile_app"],
        "Payment Authorized": ["payment_gateway_1", "payment_gateway_2"],
        "Order Packed": ["packer_1", "packer_2", "packer_3"],
        "Driver Assigned": ["dispatcher_1", "dispatcher_2"],
        "Out For Delivery": ["driver_1", "driver_2", "driver_3", "driver_4"],
        "Delivered": ["driver_1", "driver_2", "driver_3", "driver_4"],
    }

    duration_params = {
        "Order Placed": {"mean": 2, "std": 1},
        "Payment Authorized": {"mean": 3, "std": 2},
        "Order Packed": {"mean": 15, "std": 6},
        "Driver Assigned": {"mean": 5, "std": 3},
        "Out For Delivery": {"mean": 25, "std": 10},
        "Delivered": {"mean": 1, "std": 0.5},
    }

    base_start = datetime.fromisoformat(start_date)
    records = []

    anomaly_cases = set(random.sample(range(1, n_cases + 1), k=max(5, n_cases // 10)))

    for case_id in range(1, n_cases + 1):
        case_start = base_start + timedelta(
            days=random.randint(0, 29),
            hours=random.randint(8, 22),
            minutes=random.randint(0, 59),
        )

        current_time = case_start
        status = "completed"

        for act in activities:
            params = duration_params[act]
            dur = max(1, np.random.normal(params["mean"], params["std"]))

            if act == "Order Packed" and random.random() < 0.3:
                dur += np.random.uniform(10, 40)

            if act == "Out For Delivery" and case_id in anomaly_cases:
                dur += np.random.uniform(60, 180)

            duration_minutes = round(float(dur), 2)
            resource = random.choice(resources_by_activity[act])

            if act == "Delivered":
                if random.random() < 0.05 and case_id in anomaly_cases:
                    status = "failed"
                else:
                    status = "completed"

            records.append(
                {
                    "case_id": f"ORDER_{case_id:04d}",
                    "activity": act,
                    "timestamp": current_time,
                    "resource": resource,
                    "duration_minutes": duration_minutes,
                    "status": status,
                }
            )

            current_time = current_time + timedelta(minutes=duration_minutes)

    df = pd.DataFrame(records)
    df = df.sort_values(["case_id", "timestamp"]).reset_index(drop=True)
    df["timestamp"] = df["timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")
    return df


def main():
    df = simulate_event_log()
    df.to_csv(DATA_PATH, index=False)
    print(f"Saved simulated event log to: {DATA_PATH}")
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print(df.head())


if __name__ == "__main__":
    main()
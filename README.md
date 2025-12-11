# ML Retraining Airflow Pipeline

Automated ML model retraining pipeline using Apache Airflow with drift detection, evaluation, and auto-promotion.

## Features

- **Monthly scheduled retraining** (1st of each month at midnight)
- **Drift detection** using PSI and KS tests
- **Model evaluation** comparing old vs new models
- **Auto-promotion** only if new model improves by ≥2%
- **Email/Slack alerts** for retraining events

## Workflow

1. Load new data from database/warehouse
2. Detect drift (PSI > 0.2 or KS p-value < 0.05)
3. Train new model on updated data
4. Evaluate old vs new model (accuracy, F1, MAE)
5. Auto-promote if performance criteria met
6. Send notification

## Installation

1. Install Apache Airflow:
```bash
pip install apache-airflow
```

2. Copy DAG to Airflow dags folder:
```bash
cp dags/model_retraining_pipeline.py $AIRFLOW_HOME/dags/
```

3. Start Airflow:
```bash
airflow standalone
```

## Configuration

Edit `dags/model_retraining_pipeline.py` to customize:
- Email addresses for alerts
- Performance thresholds (default: 2% improvement)
- Drift thresholds (PSI: 0.2, KS: 0.05)
- Schedule interval (default: monthly)

## Retraining Triggers

**Time-based:**
- Monthly on 1st at midnight

**Performance-based:**
- Accuracy drops below 85%
- F1 score degrades by >5%
- Prediction error increases by >10%

**Data-based:**
- PSI > 0.2
- KS test p-value < 0.05

## License

MIT

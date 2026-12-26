# Q1 2027 Robotics, Teleoperation, ROS 2 & Embodied-AI Hiring Benchmark

Live open dataset and CLI benchmark tracking hands-on robotics, teleoperation, autonomous vehicle, drone, simulation, and remote robotics AI evaluation roles, refreshed daily from tracked employer job boards by [RobotTraining.jobs](https://robottraining.jobs/robot-training-jobs-report?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics).

**Snapshot verified 2026-12-26 (live JSON at `/roles.json` and `/pay.json`, CC BY 4.0):**
- **Open postings:** 1,806 across 112 tracked robotics, AV, drone, and embodied-AI employers
- **7-day hiring velocity:** 448 new postings added on already-tracked employer boards (4-week average: 40 new roles/week)

## Advertised Hourly Pay by Track (Live Market Median)

| Track | Open Postings | Median Hourly Pay | Typical Band | Live Board Link |
| --- | ---: | ---: | --- | --- |
| Robot Task Evaluation & QA | 10 | $50/hr | $35-$115/hr | [Browse roles](https://robottraining.jobs/roles/robot-qa-eval?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |
| Robot Teleoperation | 86 | $30/hr | $30-$35/hr | [Browse roles](https://robottraining.jobs/roles/teleoperation?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |
| Robot Fleet Operations | 806 | $30/hr | $25-$60/hr | [Browse roles](https://robottraining.jobs/roles/fleet-ops?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |
| AV & Drone Operators | 580 | $30/hr | $25-$50/hr | [Browse roles](https://robottraining.jobs/roles/av-drone-operator?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |
| Data & Demonstration Collection | 99 | $30/hr | $25-$45/hr | [Browse roles](https://robottraining.jobs/roles/demonstration-collection?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |
| Embodied-AI Data Annotation | 35 | $30/hr | $25-$40/hr | [Browse roles](https://robottraining.jobs/roles/embodied-annotation?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |
| Egocentric & Wearable Capture | 190 | $7/hr | $6-$24/hr | [Browse roles](https://robottraining.jobs/roles/egocentric-wearable?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics) |

## Remote Contract Tracks for Robotics, ROS 2, Simulation & RL Engineers

Alongside on-site robotics and teleoperation roles, vetted AI labs run flexible remote contracts (10+ hrs/week or 20-30 min expert sessions) for robotics, ROS 2, Isaac Sim / MuJoCo / Gazebo, CAD, and mechanical/electrical engineers:

- **Remote Robotics, Simulation & AI Evaluation Tracks ($50-$150/hr + $44-$300 paid hardware expert interviews):** [robottraining.jobs/robotics-engineer-ai-training-jobs](https://robottraining.jobs/robotics-engineer-ai-training-jobs?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics)
- **Remote CAD, CNC & Mechanical Robotics Design Roles:** [robottraining.jobs/robotics-cad-jobs](https://robottraining.jobs/robotics-cad-jobs?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics)
- **Full Live Hiring Report & Methodology (CC BY 4.0):** [robottraining.jobs/robot-training-jobs-report](https://robottraining.jobs/robot-training-jobs-report?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics)

## Pull Live Data in Python or CLI

```bash
pip install -U robottraining-jobs
robottraining-jobs benchmark
```

Or run the standalone fetcher in this repo:

```bash
python3 fetch_benchmark.py
```

- **Zenodo Open Dataset (v2.1.0):** DOI `10.5281/zenodo.25652715` (https://zenodo.org/records/25652715)
- **PyPI Package (`v1.1.0`):** https://pypi.org/project/robottraining-jobs/1.1.0/
- **License:** Data under CC BY 4.0; code under MIT.

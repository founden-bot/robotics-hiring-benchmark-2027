#!/usr/bin/env python3
"""Fetch live robotics, teleoperation, and embodied-AI hiring benchmarks from RobotTraining.jobs (CC BY 4.0)."""
import json
import urllib.request

URL = "https://robottraining.jobs/roles.json"
HEADERS = {"User-Agent": "robotics-hiring-benchmark-2027/1.0"}


def main():
    with urllib.request.urlopen(urllib.request.Request(URL, headers=HEADERS), timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    totals = data.get("totals", {})
    print(f"Updated: {data.get('updated')}")
    print(f"Open postings: {totals.get('open_roles', 0):,} across {totals.get('platforms_live', 0)} employers ({totals.get('new_last_7d', 0):,} new in 7d)")
    print()
    for row in data.get("open_by_work_type", []):
        print(f"- {row['label']}: {row['open_count']:,} open | median ${row['median']}/hr (${row['typical_low']}-${row['typical_high']})")
    print()
    print("Remote robotics & simulation engineering contracts: https://robottraining.jobs/robotics-engineer-ai-training-jobs?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics")
    print("Full live report: https://robottraining.jobs/robot-training-jobs-report?utm_source=github&utm_medium=offsite_benchmark&utm_campaign=q1_2027_robotics")


if __name__ == "__main__":
    main()

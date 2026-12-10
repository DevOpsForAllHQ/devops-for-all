#!/usr/bin/env python3
"""Health check for the coffee shop servers."""
import argparse
import json
import logging
import shutil
import subprocess
import sys

import requests
import yaml


def check_disk(path, limit):
    usage = shutil.disk_usage(path)
    percent = round(usage.used / usage.total * 100)
    return {"check": f"disk {path}", "ok": percent < limit,
            "detail": f"{percent}% used"}


def check_process(name):
    result = subprocess.run(["pgrep", "-x", name],
                            capture_output=True, text=True,
                            timeout=5)
    if result.returncode == 0:
        detail = "running"
    else:
        detail = "not running"
    return {"check": f"process {name}",
            "ok": result.returncode == 0, "detail": detail}


def check_url(name, url):
    result = {"check": f"http {name}", "ok": False}
    try:
        response = requests.get(url, timeout=3)
    except requests.exceptions.RequestException as e:
        result["detail"] = type(e).__name__
        return result
    result["ok"] = response.status_code == 200
    result["detail"] = f"HTTP {response.status_code}"
    return result


def run_checks(config):
    disk = config["disk"]
    results = [check_disk(disk["path"], disk["limit"]),
               check_process(config["process"])]
    for server in config["servers"]:
        result = check_url(server["name"], server["url"])
        results.append(result)
    return results


def print_table(results):
    for result in results:
        if result["ok"]:
            status = "OK"
        else:
            status = "FAIL"
        check = result["check"]
        print(f"{status:<5}{check:<18}{result['detail']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", help="YAML file to read")
    parser.add_argument("--json", action="store_true",
                        help="print JSON, not a table")
    args = parser.parse_args()

    logging.basicConfig(
        filename="healthcheck.log", level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s")

    with open(args.config, encoding="utf-8") as f:
        config = yaml.safe_load(f)

    results = run_checks(config)
    failed = [r for r in results if not r["ok"]]
    for result in failed:
        logging.error("%s: %s", result["check"],
                      result["detail"])
    logging.info("%d checks, %d failed",
                 len(results), len(failed))

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_table(results)
    if failed:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

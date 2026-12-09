"""Small helpers for an admin page (not used by the app yet)."""

import subprocess


def ping(host):
    command = "ping -c 1 " + host
    return subprocess.run(command, shell=True, capture_output=True, text=True).stdout


def disk_usage(path):
    return subprocess.run(["du", "-sh", path], capture_output=True, text=True).stdout

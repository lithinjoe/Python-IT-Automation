# Python IT Automation

A simple Python script that collects system information and checks resource usage on Linux.

## Features

- Operating system, kernel and architecture information
- Total, used and available disk space
- Total and available memory
- Warning when disk usage reaches 90 percent

## Requirements

- Python 3
- Linux or Ubuntu on WSL2

No external Python packages are required.

## Usage

    python3 system_health.py

## Test Results

The script was tested on Ubuntu 26.04.1 LTS running on WSL2.

- Architecture: x86_64
- Total memory: 7.60 GiB
- Available memory: 7.07 GiB
- Disk usage: 0.1%
- Disk status: OK

## Warning Test

The low disk space warning was tested using a temporary copy of the script with simulated disk usage of 95 percent.

Output:

    Disk usage: 95.0%
    Warning: Low disk space

The test was successful without changing actual disk usage.

## Purpose

This project was created to practise basic Python programming and understand how scripts can automate routine IT support tasks.

# Python Infrastructure Monitoring

## Project Overview
A Python-based infrastructure monitoring tool developed in Termux.

## Features
- Operating system identification
- Memory usage monitoring
- Storage usage monitoring
- Resource health classification
- Critical and warning thresholds
- Automated monitoring report
- Unit testing

## Technologies
- Python 3.13
- Python Standard Library
- Linux / Android
- Termux

## Resource Thresholds
- NORMAL: Below 85%
- WARNING: 85% to below 95%
- CRITICAL: 95% and above
- REVIEW: Resource information unavailable

## Execution
python infrastructure_monitor.py
python resource_alerts.py

## Run Tests
python -m unittest -v

## Project Status
LAB004 completed and tested.

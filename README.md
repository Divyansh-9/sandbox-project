# Sandbox Project

A lightweight sandbox environment for running untrusted Python code with resource limits and file system isolation.

## Features

- **CPU Limits**: Restrict CPU usage time
- **Memory Limits**: Cap memory consumption
- **File System Isolation**: Restrict file access to sandbox directory
- **Process Monitoring**: Real-time CPU and memory monitoring
- **Timeout Protection**: Automatically kill runaway processes
- **Logging & Visualization**: Log and visualize resource usage

## Usage

### Basic Usage

```bash
python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py
```

### With Logging

You can pipe the output to a log file and analyze it later:

```bash
python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py | tee sandbox_log.txt
```

This will:
- Display the output in real-time on your terminal
- Save the output to `sandbox_log.txt` for later analysis

### Visualizing Memory Usage

After running the sandbox and creating a log file, you can visualize the memory usage:

```python
import matplotlib.pyplot as plt

# Parse memory data from log
data = [float(line.split('|')[1].split()[1]) for line in open('sandbox_log.txt') if 'Memory' in line]

# Create plot
plt.plot(data)
plt.xlabel('Time (s)')
plt.ylabel('Memory (MB)')
plt.show()
```

Or use the provided script:

```bash
python3 visualize_log.py
```

## Installation

1. Install required dependencies:
```bash
source venv/bin/activate
pip install psutil matplotlib
```

## Project Structure

```
sandbox_project/
├── src/
│   └── sandbox.py          # Main sandbox implementation
├── sandbox_dir/            # Isolated directory for sandboxed processes
├── test_script.py          # Test script for sandbox
├── visualize_log.py        # Visualization utility
└── docs/
    └── logging_visualization.md  # Detailed logging documentation
```

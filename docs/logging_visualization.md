# Sandbox Logging and Visualization

## How to Log Sandbox Output

You can pipe the output to a log file and analyze it later:

```bash
python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py | tee sandbox_log.txt
```

This will:
- Display the output in real-time on your terminal
- Save the output to `sandbox_log.txt` for later analysis

## Visualizing Memory Usage

After running the sandbox and creating a log file, you can visualize the memory usage:

### Option 1: Using the provided script

```bash
python3 visualize_log.py
```

### Option 2: Manual visualization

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

## Installing matplotlib (if needed)

If you don't have matplotlib installed:

```bash
source venv/bin/activate
pip install matplotlib
```

## Example Workflow

1. Run sandbox with logging:
   ```bash
   python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py | tee sandbox_log.txt
   ```

2. Visualize the results:
   ```bash
   python3 visualize_log.py
   ```

3. Analyze the log file manually:
   ```bash
   cat sandbox_log.txt
   ```

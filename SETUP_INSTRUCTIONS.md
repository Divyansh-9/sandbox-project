# Setup Instructions for Sandbox Project

## Initial Setup (For Future Reference)

### 1. Clone the Repository
```bash
git clone git@github.com:Divyansh-9/sandbox-project.git
cd sandbox-project
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# OR
venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Sandbox Root (Optional - for chroot)
```bash
# Create jail directory
mkdir -p sandbox_root

# Copy Python binary (requires sudo)
sudo cp /usr/bin/python3 sandbox_root/

# Or use the helper script
bash setup_jail.sh
```

### 5. Create Logs Directory
```bash
mkdir -p logs
```

## Running the Sandbox

### Basic Usage
```bash
python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py
```

### With No-Chroot Option
```bash
python3 src/sandbox_test.py --cpu 5 --mem 50 --no-chroot python3 test_script.py
```

### Command Line Arguments
- `--cpu SECONDS`: CPU time limit in seconds
- `--mem MEGABYTES`: Memory limit in MB
- `--no-chroot`: Disable chroot isolation (for testing)

## Analyzing Logs

### Visualize Memory Usage
```bash
python3 visualize_log.py logs/sandbox_run_YYYYMMDD_HHMMSS.log
```
This creates `memory_usage_graph.png`

### Analyze Log Statistics
```bash
python3 analyze_log.py logs/sandbox_run_YYYYMMDD_HHMMSS.log
```

## Project Structure
```
sandbox_project/
├── src/
│   ├── __init__.py
│   ├── sandbox.py          # Main sandbox with chroot
│   └── sandbox_test.py     # Test version with --no-chroot option
├── tests/
│   └── __init__.py
├── docs/
│   ├── logging_visualization.md
│   └── setup_guide.md
├── logs/                   # Execution logs (auto-generated)
├── sandbox_root/          # Chroot jail directory
├── test_script.py         # Sample test script
├── visualize_log.py       # Memory graph generator
├── analyze_log.py         # Log analyzer
├── setup_jail.sh          # Jail setup helper
├── requirements.txt       # Python dependencies
├── .gitignore
├── README.md
└── IMPLEMENTATION_STATUS.md

## SSH Key for GitHub (Current Session)

The SSH key for this repository is stored in:
- Private key: `git_key_project` (DO NOT SHARE)
- Public key: `git_key_project.pub`

**Public Key:**
```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICltmVjD6zn+Chhdl78qOBGnNk5hbZnUYLHiTTaQq13t divyanshuniyal185@gmail.com
```

**To use this key:**
1. Add it to GitHub: https://github.com/settings/keys
2. Add to SSH agent: `ssh-add ~/sandbox_project/git_key_project`

## Dependencies
- Python 3.12+
- psutil 7.1.0
- matplotlib 3.10.6

## Features
✅ CPU and memory resource limits
✅ Process isolation with fork
✅ File system isolation with chroot
✅ Real-time monitoring
✅ Timeout protection
✅ Persistent logging with timestamps
✅ Memory usage visualization
✅ Log analysis with statistics

## Notes
- The sandbox requires root privileges for chroot functionality
- Use `sandbox_test.py` with `--no-chroot` for testing without root
- Logs are automatically timestamped and stored in `logs/` directory
- Virtual environment (`venv/`) is excluded from git tracking

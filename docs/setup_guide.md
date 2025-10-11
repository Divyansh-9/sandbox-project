# Sandbox Setup Guide

## Current Status

✅ Folder structure created:
- `sandbox_root/` - Jail directory
- `logs/` - Log files directory
- `src/sandbox.py` - Updated with chroot jail and logging

✅ Code updated with:
- chroot() jail isolation
- Persistent logging to `logs/` directory
- Enhanced error handling
- PID monitoring

## Setup Instructions

### Option 1: With sudo (Full chroot isolation)

1. Run the jail setup script:
```bash
sudo ./setup_jail.sh
```

2. Run the sandbox:
```bash
sudo python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py
```

### Option 2: Without sudo (Testing without chroot)

For testing without root privileges, you can temporarily comment out the chroot lines in `src/sandbox.py`:

```python
# Temporarily comment these lines for non-root testing:
# os.chroot(JAIL_DIR)
# os.chdir("/")
```

Then run normally:
```bash
python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py
```

## Required Files in Jail

The jail needs these files to work:
- `python3` (or python3.12) binary
- `bash` binary  
- `test_script.py` (your test file)
- Eventually: necessary libraries from `/lib` and `/lib64`

## Viewing Logs

After running, check the logs:
```bash
cat logs/sandbox_run_*.log
```

Or list all logs:
```bash
ls -lth logs/
```

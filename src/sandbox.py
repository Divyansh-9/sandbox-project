import os
import resource
import psutil
import time
import argparse
import signal
import sys
from datetime import datetime

LOG_DIR = os.path.expanduser("~/sandbox_project/logs")
JAIL_DIR = os.path.expanduser("~/sandbox_project/sandbox_root")

def log_message(message, log_file):
    print(message)
    with open(log_file, "a") as f:
        f.write(message + "\n")

def run_sandbox(command, cpu_limit=5, mem_limit=50*1024*1024):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(LOG_DIR, f"sandbox_run_{timestamp}.log")
    os.makedirs(LOG_DIR, exist_ok=True)

    log_message(f"[Sandbox] Launching: {' '.join(command)}", log_file)
    pid = os.fork()

    if pid == 0:
        # ---------------- CHILD ----------------
        try:
            # Step 1 – Apply resource limits
            resource.setrlimit(resource.RLIMIT_CPU, (cpu_limit, cpu_limit))
            resource.setrlimit(resource.RLIMIT_AS, (mem_limit, mem_limit))

            # Step 2 – Restrict file access (jail)
            os.chroot(JAIL_DIR)
            os.chdir("/")

            # Step 3 – Replace with the target process
            os.execvp(command[0], command)

        except PermissionError:
            print("[Child] Permission denied – requires sudo for chroot()")
            os._exit(1)
        except FileNotFoundError:
            print(f"[Child] Command not found: {command[0]}")
            os._exit(1)
        except Exception as e:
            print(f"[Child] Error: {e}")
            os._exit(1)

    else:
        # ---------------- PARENT ----------------
        log_message(f"[Parent] Monitoring PID {pid}", log_file)
        proc = psutil.Process(pid)
        start_time = time.time()

        try:
            while True:
                if not proc.is_running():
                    log_message(f"[Sandbox] Process {pid} exited normally.", log_file)
                    break

                cpu = proc.cpu_percent(interval=1)
                mem = proc.memory_info().rss / 1024 / 1024
                log_message(f"[Monitor] CPU: {cpu:.2f}% | Memory: {mem:.2f} MB", log_file)

                if time.time() - start_time > cpu_limit + 2:
                    proc.kill()
                    log_message(f"[Sandbox] Process {pid} killed after timeout.", log_file)
                    break

        except psutil.NoSuchProcess:
            log_message(f"[Sandbox] Process {pid} already exited.", log_file)
        except KeyboardInterrupt:
            proc.kill()
            log_message(f"[Sandbox] Interrupted manually, process {pid} killed.", log_file)
        finally:
            try:
                os.waitpid(pid, 0)
            except ChildProcessError:
                pass

        log_message(f"[Sandbox] Log saved to {log_file}", log_file)

def main():
    parser = argparse.ArgumentParser(description="Sandbox – Isolation with Logging")
    parser.add_argument("command", nargs="+", help="Command to run (e.g., python3 script.py)")
    parser.add_argument("--cpu", type=int, default=5, help="CPU time limit in s")
    parser.add_argument("--mem", type=int, default=50, help="Memory limit in MB")
    args = parser.parse_args()

    run_sandbox(args.command, args.cpu, args.mem * 1024 * 1024)

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("[Warning] For chroot() file isolation, run this script with sudo:")
        print("  sudo python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py")
    main()

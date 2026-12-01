# OSim – Operating System Resource Management Simulator

## 1. Project Overview

OSim is a Python-based Operating System Resource Management Simulator developed to demonstrate important operating system algorithms.

It provides an integrated menu-driven application to simulate CPU scheduling, memory management, deadlock handling, and disk scheduling. It also uses Bash scripts to display Linux system information and summarize application activity logs.

## 2. Technologies Used

- **Python 3** – Implementation of operating system algorithms
- **Ubuntu Linux / WSL2** – Execution environment
- **Bash Scripting** – Linux system information and log management
- **Matplotlib** – Performance comparison charts
- **Git** – Version control

## 3. Modules and Features

### A. CPU Scheduling

The simulator implements five CPU scheduling algorithms:

- First Come First Serve (FCFS)
- Shortest Job First (SJF)
- Shortest Remaining Time First (SRTF)
- Round Robin (RR)
- Priority Scheduling

The module calculates waiting time, turnaround time, response time, and scheduling order.

### B. Memory Management

**Page Replacement Algorithms:**
- FIFO (First In First Out)
- LRU (Least Recently Used)
- OPT (Optimal Page Replacement)

**Memory Allocation Algorithms:**
- First Fit
- Best Fit
- Worst Fit

The page replacement module calculates page faults and maintains frame history.

### C. Deadlock Management

The simulator demonstrates:

- Banker's Safety Algorithm
- Resource Request Algorithm
- Deadlock Detection Algorithm

These algorithms help analyse resource allocation and determine whether a system is in a safe state.

### D. Disk Scheduling

Six disk scheduling algorithms are implemented:

- FCFS
- SSTF
- SCAN
- C-SCAN
- LOOK
- C-LOOK

The module calculates disk head movement for different request sequences.

### E. Bash Integration

Three Bash scripts are included:

- `sysinfo.sh` – Displays Linux system information, CPU details, memory usage, and disk usage.
- `log_summary.sh` – Displays application activity logs and summarizes recent entries.
- `run_all.sh` – Runs chart generation, automated tests, system information, the simulator, and the log summary.

## 4. Project Structure

```text
OSim/
│
├── main.py
├── config.py
├── requirements.txt
│
├── modules/
│   ├── scheduler.py
│   ├── memory.py
│   ├── deadlock.py
│   ├── disk.py
│   └── analysis.py
│
├── utils/
│   ├── validators.py
│   ├── reporting.py
│   ├── logger.py
│   └── bash_bridge.py
│
├── bash/
│   ├── sysinfo.sh
│   ├── log_summary.sh
│   └── run_all.sh
│
├── tests/
│   └── test_osim.py
│
├── data/
├── outputs/
│   ├── charts/
│   ├── traces/
│   ├── screenshots/
│   └── logs/
│
└── README.md
```

## 5. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/AdiiForkHere/Operating_system_Resource_Management_Simulator.Capstone
cd OSim
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Simulator

```bash
python main.py
```

### Step 5: Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### Step 6: Generate Comparison Charts

```bash
python -m modules.analysis
```

### Step 7: Run the Complete Project Pipeline

```bash
bash bash/run_all.sh
```

## 6. Output and Results

The project demonstrates:

- CPU scheduling performance and process timing.
- Page replacement and memory allocation results.
- Deadlock safety analysis and resource allocation.
- Disk scheduling and total head movement.
- Linux system information.
- Application activity logs.
- Comparison charts for CPU scheduling, page replacement, and disk scheduling.

**Note:** The current comparison charts use predefined reference datasets. They are intended to illustrate algorithm comparisons and are not dynamically calculated from each simulator run.

## 7. Testing

The project includes automated unit tests using Python's built-in `unittest` framework.

The current test suite contains 10 tests covering selected CPU scheduling, memory management, deadlock, and disk scheduling functionality.

All 10 tests passed during the latest execution.

## 8. Platform

- Ubuntu Linux
- Windows Subsystem for Linux (WSL2)
- Python 3

## 9. Conclusion

OSim provides a practical demonstration of important operating system resource-management concepts through Python algorithms and Bash scripting.

It combines CPU scheduling, memory management, deadlock handling, and disk scheduling in a single menu-driven application, helping students understand how operating systems manage processes and system resources.

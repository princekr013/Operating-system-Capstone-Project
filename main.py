from utils.logger import log_info, log_error
from utils.bash_bridge import run_bash_script
from modules.scheduler import (
    fcfs, sjf, srtf, round_robin, priority_scheduling
)
from modules.memory import page_replacement, memory_allocation
from modules.deadlock import bankers_safety
from modules.disk import disk_scheduling


def cpu_menu():
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
        {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3},
        {"pid": "P4", "arrival": 3, "burst": 6, "priority": 2}
    ]

    algorithms = [
        fcfs(processes),
        sjf(processes),
        srtf(processes),
        round_robin(processes, 4),
        priority_scheduling(processes)
    ]

    for result in algorithms:
        print("\n", result["algorithm"])
        print("Gantt:", result["gantt"])
        for p in result["results"]:
            print(p)

        avg = sum(p["waiting"] for p in result["results"]) / len(processes)
        print("Average Waiting Time:", round(avg, 2))


def memory_menu():
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
    for algorithm in ["FIFO", "LRU", "OPT"]:
        result = page_replacement(pages, 3, algorithm)
        print(algorithm, "Page Faults:", result["faults"])

    blocks = [100, 500, 200, 300, 600]
    processes = [212, 417, 112, 426]

    for algorithm in ["First Fit", "Best Fit", "Worst Fit"]:
        print(algorithm, memory_allocation(
            blocks, processes, algorithm
        ))


def deadlock_menu():
    available = [3, 3, 2]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]

    result = bankers_safety(available, maximum, allocation)

    if result["safe"]:
        print("System is SAFE")
        print("Safe Sequence:", result["sequence"])
    else:
        print("System is UNSAFE")


def disk_menu():
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    results = disk_scheduling(requests, 53)

    for algorithm, result in results.items():
        print(
            algorithm,
            "Order:", result["order"],
            "Movement:", result["total_movement"]
        )



def main():
    while True:
        print("\n========== OSIM ==========")
        print("1. CPU Scheduling")
        print("2. Memory Management")
        print("3. Deadlock Management")
        print("4. Disk Scheduling")
        print("5. Linux System Information")
        print("6. Exit")

        choice = input("Enter your choice: ")
        log_info(f"User selected menu option: {choice}")
        try:
            if choice == "1":
                cpu_menu()
            elif choice == "2":
                memory_menu()
            elif choice == "3":
                deadlock_menu()
            elif choice == "4":
                disk_menu()
            elif choice == "5":
                print(run_bash_script("sysinfo.sh"))
            elif choice == "6":
                print("Thank you for using OSim!")
                break
            else:
                print("Invalid choice. Try again.")

        except Exception as error:
            print("Error:", error)
            log_error(str(error))

if __name__ == "__main__":
    main()

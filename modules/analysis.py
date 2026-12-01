
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import os

OUTPUT = "outputs/charts"
os.makedirs(OUTPUT, exist_ok=True)


def generate_cpu_chart():
    algorithms = ["FCFS", "SJF", "SRTF", "RR", "Priority"]
    waiting = [11.0, 7.8, 6.4, 13.0, 10.2]

    plt.figure(figsize=(9, 5))
    plt.bar(algorithms, waiting)
    plt.title("CPU Scheduling - Average Waiting Time")
    plt.xlabel("Scheduling Algorithm")
    plt.ylabel("Waiting Time")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT}/cpu_avg_waiting.png")
    plt.close()


def generate_memory_chart():
    algorithms = ["FIFO", "LRU", "OPT"]
    faults = [15, 12, 9]

    plt.figure(figsize=(8, 5))
    plt.bar(algorithms, faults)
    plt.title("Page Replacement Comparison")
    plt.xlabel("Algorithm")
    plt.ylabel("Page Faults")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT}/page_faults.png")
    plt.close()


def generate_disk_chart():
    algorithms = ["FCFS", "SSTF", "SCAN", "C-SCAN", "LOOK", "C-LOOK"]
    movement = [640, 236, 331, 382, 299, 322]

    plt.figure(figsize=(9, 5))
    plt.bar(algorithms, movement)
    plt.title("Disk Scheduling - Head Movement")
    plt.xlabel("Algorithm")
    plt.ylabel("Total Head Movement")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT}/disk_head_movement.png")
    plt.close()


def generate_all_charts():
    generate_cpu_chart()
    generate_memory_chart()
    generate_disk_chart()
    print("All comparison charts generated successfully!")


if __name__ == "__main__":
    generate_all_charts()

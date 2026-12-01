
def validate_processes(processes):
    if not isinstance(processes, list) or not processes:
        raise ValueError("Process list cannot be empty.")

    pids = set()

    for p in processes:
        if p["pid"] in pids:
            raise ValueError("Duplicate Process ID.")

        pids.add(p["pid"])

        if p["arrival"] < 0:
            raise ValueError("Arrival time cannot be negative.")

        if p["burst"] <= 0:
            raise ValueError("Burst time must be positive.")

        if p["priority"] < 0:
            raise ValueError("Priority cannot be negative.")

    return True


def validate_frames(frames):
    if not isinstance(frames, int) or not 1 <= frames <= 64:
        raise ValueError("Frames must be between 1 and 64.")

    return True


def validate_quantum(quantum):
    if not isinstance(quantum, int) or quantum <= 0:
        raise ValueError("Quantum must be positive.")

    return True


def validate_disk_requests(requests, disk_size):
    if disk_size <= 0:
        raise ValueError("Invalid disk size.")

    for request in requests:
        if not isinstance(request, int) or not 0 <= request < disk_size:
            raise ValueError("Invalid disk cylinder.")

    return True

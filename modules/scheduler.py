
def fcfs(processes):
    jobs = sorted(processes, key=lambda p: (p["arrival"], p["pid"]))
    time = 0
    gantt = []
    results = []

    for p in jobs:
        start = max(time, p["arrival"])
        end = start + p["burst"]
        gantt.append((p["pid"], start, end))
        results.append({
            "pid": p["pid"],
            "waiting": start - p["arrival"],
            "turnaround": end - p["arrival"],
            "response": start - p["arrival"]
        })
        time = end

    return {"algorithm": "FCFS", "gantt": gantt, "results": results}


def sjf(processes):
    remaining = [p.copy() for p in processes]
    time, gantt, results = 0, [], []

    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]

        if not ready:
            time = min(p["arrival"] for p in remaining)
            continue

        p = min(ready, key=lambda x: (x["burst"], x["arrival"]))
        start = time
        end = start + p["burst"]

        gantt.append((p["pid"], start, end))
        results.append({
            "pid": p["pid"],
            "waiting": start - p["arrival"],
            "turnaround": end - p["arrival"],
            "response": start - p["arrival"]
        })

        time = end
        remaining.remove(p)

    return {"algorithm": "SJF", "gantt": gantt, "results": results}


def srtf(processes):
    jobs = [p.copy() for p in processes]
    remaining = {p["pid"]: p["burst"] for p in jobs}
    first_start = {}
    completion = {}
    gantt = []
    time = 0

    while len(completion) < len(jobs):
        ready = [p for p in jobs
                 if p["arrival"] <= time
                 and remaining[p["pid"]] > 0
                 and p["pid"] not in completion]

        if not ready:
            time += 1
            continue

        p = min(ready, key=lambda x: remaining[x["pid"]])
        pid = p["pid"]

        first_start.setdefault(pid, time)

        if gantt and gantt[-1][0] == pid and gantt[-1][2] == time:
            old = gantt.pop()
            gantt.append((pid, old[1], time + 1))
        else:
            gantt.append((pid, time, time + 1))

        remaining[pid] -= 1
        time += 1

        if remaining[pid] == 0:
            completion[pid] = time

    results = []
    for p in jobs:
        pid = p["pid"]
        turnaround = completion[pid] - p["arrival"]
        results.append({
            "pid": pid,
            "waiting": turnaround - p["burst"],
            "turnaround": turnaround,
            "response": first_start[pid] - p["arrival"]
        })

    return {"algorithm": "SRTF", "gantt": gantt, "results": results}


def round_robin(processes, quantum=4):
    jobs = sorted([p.copy() for p in processes],
                  key=lambda p: (p["arrival"], p["pid"]))
    remaining = {p["pid"]: p["burst"] for p in jobs}
    first_start, completion = {}, {}
    queue, gantt = [], []
    time, index = 0, 0

    while len(completion) < len(jobs):
        while index < len(jobs) and jobs[index]["arrival"] <= time:
            queue.append(jobs[index])
            index += 1

        if not queue:
            time = jobs[index]["arrival"]
            continue

        p = queue.pop(0)
        pid = p["pid"]
        first_start.setdefault(pid, time)

        duration = min(quantum, remaining[pid])
        start = time
        time += duration
        remaining[pid] -= duration
        gantt.append((pid, start, time))

        while index < len(jobs) and jobs[index]["arrival"] <= time:
            queue.append(jobs[index])
            index += 1

        if remaining[pid] > 0:
            queue.append(p)
        else:
            completion[pid] = time

    results = []
    for p in jobs:
        pid = p["pid"]
        turnaround = completion[pid] - p["arrival"]
        results.append({
            "pid": pid,
            "waiting": turnaround - p["burst"],
            "turnaround": turnaround,
            "response": first_start[pid] - p["arrival"]
        })

    return {"algorithm": "Round Robin", "gantt": gantt, "results": results}


def priority_scheduling(processes):
    remaining = [p.copy() for p in processes]
    time, gantt, results = 0, [], []

    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]

        if not ready:
            time = min(p["arrival"] for p in remaining)
            continue

        p = min(ready, key=lambda x: (x["priority"], x["arrival"]))
        start = time
        end = start + p["burst"]

        gantt.append((p["pid"], start, end))
        results.append({
            "pid": p["pid"],
            "waiting": start - p["arrival"],
            "turnaround": end - p["arrival"],
            "response": start - p["arrival"]
        })

        time = end
        remaining.remove(p)

    return {"algorithm": "Priority", "gantt": gantt, "results": results}

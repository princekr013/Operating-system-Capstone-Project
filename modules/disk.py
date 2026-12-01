
def disk_scheduling(requests, head, direction="right", disk_size=200):
    results = {}

    # FCFS
    results["FCFS"] = requests.copy()

    # SSTF
    remaining = requests.copy()
    current = head
    sstf = []

    while remaining:
        nearest = min(remaining, key=lambda x: abs(x - current))
        sstf.append(nearest)
        current = nearest
        remaining.remove(nearest)

    results["SSTF"] = sstf

    left = sorted([x for x in requests if x < head])
    right = sorted([x for x in requests if x >= head])

    if direction == "right":
        results["SCAN"] = right + [disk_size - 1] + left[::-1]
        results["C-SCAN"] = right + [disk_size - 1, 0] + left
        results["LOOK"] = right + left[::-1]
        results["C-LOOK"] = right + left

    else:
        results["SCAN"] = left[::-1] + [0] + right
        results["C-SCAN"] = left[::-1] + [0, disk_size - 1] + right[::-1]
        results["LOOK"] = left[::-1] + right
        results["C-LOOK"] = left[::-1] + right[::-1]

    output = {}

    for algorithm, order in results.items():
        movement = 0
        current = head

        for track in order:
            movement += abs(track - current)
            current = track

        output[algorithm] = {
            "order": order,
            "total_movement": movement,
            "path": [head] + order
        }

    return output

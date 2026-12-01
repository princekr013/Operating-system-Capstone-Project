
def bankers_safety(available, maximum, allocation):
    n = len(allocation)
    m = len(available)

    need = [
        [maximum[i][j] - allocation[i][j] for j in range(m)]
        for i in range(n)
    ]

    work = available.copy()
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        found = False

        for i in range(n):
            if not finish[i] and all(
                need[i][j] <= work[j] for j in range(m)
            ):
                work = [
                    work[j] + allocation[i][j] for j in range(m)
                ]
                finish[i] = True
                safe_sequence.append(i)
                found = True

        if not found:
            return {
                "safe": False,
                "sequence": [],
                "need": need
            }

    return {
        "safe": True,
        "sequence": safe_sequence,
        "need": need
    }


def resource_request(available, maximum, allocation, pid, request):
    if any(request[j] > maximum[pid][j] - allocation[pid][j]
           for j in range(len(available))):
        return {"granted": False, "reason": "Exceeds declared need"}

    if any(request[j] > available[j] for j in range(len(available))):
        return {"granted": False, "reason": "Resources unavailable"}

    new_available = [
        available[j] - request[j] for j in range(len(available))
    ]

    new_allocation = [row.copy() for row in allocation]
    new_allocation[pid] = [
        new_allocation[pid][j] + request[j]
        for j in range(len(available))
    ]

    safety = bankers_safety(
        new_available, maximum, new_allocation
    )

    if safety["safe"]:
        return {
            "granted": True,
            "available": new_available,
            "allocation": new_allocation,
            "sequence": safety["sequence"]
        }

    return {"granted": False, "reason": "Unsafe state"}


def detect_deadlock(available, allocation, request):
    work = available.copy()
    n = len(allocation)
    finish = [not any(row) for row in allocation]

    changed = True
    while changed:
        changed = False

        for i in range(n):
            if not finish[i] and all(
                request[i][j] <= work[j]
                for j in range(len(work))
            ):
                work = [
                    work[j] + allocation[i][j]
                    for j in range(len(work))
                ]
                finish[i] = True
                changed = True

    return [i for i in range(n) if not finish[i]]

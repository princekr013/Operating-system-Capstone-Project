
def page_replacement(pages, frames_count, algorithm):
    frames = []
    faults = 0
    history = []

    for i, page in enumerate(pages):
        hit = page in frames

        if not hit:
            faults += 1
            if len(frames) < frames_count:
                frames.append(page)
            else:
                if algorithm == "FIFO":
                    victim = i - 1
                    # Find the oldest loaded page
                    victim_page = frames[0]
                elif algorithm == "LRU":
                    victim_page = min(
                        frames,
                        key=lambda x: max(
                            (j for j in range(i) if pages[j] == x),
                            default=-1
                        )
                    )
                elif algorithm == "OPT":
                    victim_page = max(
                        frames,
                        key=lambda x: next(
                            (j for j in range(i + 1, len(pages))
                             if pages[j] == x),
                            float("inf")
                        )
                    )
                else:
                    raise ValueError("Unknown algorithm")

                if algorithm == "FIFO":
                    frames.pop(0)
                else:
                    frames.remove(victim_page)

                frames.append(page)

        history.append({
            "page": page,
            "frames": frames.copy(),
            "hit": hit,
            "fault": not hit
        })

    return {
        "algorithm": algorithm,
        "faults": faults,
        "history": history
    }


def memory_allocation(blocks, processes, algorithm):
    available = blocks.copy()
    allocation = [-1] * len(processes)

    for i, size in enumerate(processes):
        candidates = [
            j for j, block in enumerate(available)
            if block >= size
        ]

        if not candidates:
            continue

        if algorithm == "First Fit":
            index = candidates[0]
        elif algorithm == "Best Fit":
            index = min(candidates, key=lambda j: available[j])
        elif algorithm == "Worst Fit":
            index = max(candidates, key=lambda j: available[j])
        else:
            raise ValueError("Unknown allocation algorithm")

        allocation[i] = index
        available[index] -= size

    return {
        "algorithm": algorithm,
        "allocation": allocation,
        "remaining_blocks": available
    }

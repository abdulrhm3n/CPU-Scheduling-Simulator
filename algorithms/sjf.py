
def sjf(processes):

    # Copy processes list
    processes = processes.copy()

    completed = []
    current_time = 0

    while len(completed) < len(processes):

        # Find processes that have arrived
        available = [
            p for p in processes
            if p not in completed
            and p.arrival_time <= current_time
        ]

        # If no process is available, move time forward
        if not available:
            current_time = min(
                p.arrival_time
                for p in processes
                if p not in completed
            )
            continue

        # Select process with shortest burst time
        selected = min(
            available,
            key=lambda p: (p.burst_time, p.arrival_time, p.pid)
        )

        # Calculate completion time
        current_time += selected.burst_time
        selected.completion_time = current_time

        # Calculate turnaround time
        selected.turnaround_time = (
            selected.completion_time - selected.arrival_time
        )

        # Calculate waiting time
        selected.waiting_time = (
            selected.turnaround_time - selected.burst_time
        )

        selected.response_time = selected.waiting_time

        completed.append(selected)

    return completed

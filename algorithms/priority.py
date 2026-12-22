
def priority_scheduling(processes):

    processes = processes.copy()

    completed = []
    current_time = 0

    while len(completed) < len(processes):

        # Find available processes
        available = [
            p for p in processes
            if p not in completed
            and p.arrival_time <= current_time
        ]

        # If no process is available
        if not available:

            current_time = min(
                p.arrival_time
                for p in processes
                if p not in completed
            )

            continue

        # Select process with highest priority
        selected = min(
            available,
            key=lambda p: (
                p.priority,
                p.arrival_time,
                p.pid
            )
        )

        # Execute the selected process
        current_time += selected.burst_time

        selected.completion_time = current_time

        # Calculate Turnaround Time
        selected.turnaround_time = (
            selected.completion_time
            - selected.arrival_time
        )

        # Calculate Waiting Time
        selected.waiting_time = (
            selected.turnaround_time
            - selected.burst_time
        )

        # Calculate Response Time
        selected.response_time = selected.waiting_time

        completed.append(selected)

    return completed


def priority_preemptive(processes):

    processes = processes.copy()

    # Remaining burst time for each process
    remaining_time = {
        p.pid: p.burst_time for p in processes
    }

    completed = []
    current_time = 0
    gantt_segments = []

    while len(completed) < len(processes):

        # Find available processes
        available = [
            p for p in processes
            if p not in completed
            and p.arrival_time <= current_time
            and remaining_time[p.pid] > 0
        ]

        # If no process is available
        if not available:

            if (
                gantt_segments
                and gantt_segments[-1]["Process"] == "Idle"
            ):
                gantt_segments[-1]["End"] += 1

            else:
                gantt_segments.append({
                    "Process": "Idle",
                    "Start": current_time,
                    "End": current_time + 1
                })

            current_time += 1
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

        # Set response time on first execution
        if remaining_time[selected.pid] == selected.burst_time:

            selected.response_time = (
                current_time - selected.arrival_time
            )

        # Update Gantt Chart
        if (
            gantt_segments
            and gantt_segments[-1]["Process"] == selected.pid
        ):

            gantt_segments[-1]["End"] += 1

        else:

            gantt_segments.append({
                "Process": selected.pid,
                "Start": current_time,
                "End": current_time + 1
            })

        # Execute for one time unit
        remaining_time[selected.pid] -= 1
        current_time += 1

        # Check if process is completed
        if remaining_time[selected.pid] == 0:

            selected.completion_time = current_time

            selected.turnaround_time = (
                selected.completion_time
                - selected.arrival_time
            )

            selected.waiting_time = (
                selected.turnaround_time
                - selected.burst_time
            )

            completed.append(selected)

    return completed, gantt_segments

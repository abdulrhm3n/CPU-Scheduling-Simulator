def fcfs(processes):

    # Sort processes by arrival time
    processes = sorted(processes, key=lambda p: p.arrival_time)

    current_time = 0

    for process in processes:

        # Check if CPU is idle
        if current_time < process.arrival_time:
            current_time = process.arrival_time

        # Calculate completion time
        current_time += process.burst_time
        process.completion_time = current_time

        # Calculate turnaround time
        process.turnaround_time = (
            process.completion_time - process.arrival_time
        )

        # Calculate waiting time
        process.waiting_time = (
            process.turnaround_time - process.burst_time
        )

        process.response_time = process.waiting_time

    return processes
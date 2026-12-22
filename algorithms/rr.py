
from collections import deque


def rr(processes, quantum):

    processes = processes.copy()

    # Sort processes by arrival time
    processes.sort(key=lambda p: (p.arrival_time, p.pid))

    # Remaining burst time
    remaining_time = {
        p.pid: p.burst_time for p in processes
    }

    ready_queue = deque()

    completed = []
    gantt_segments = []

    current_time = 0
    next_process = 0

    while len(completed) < len(processes):

        # Add arrived processes to ready queue
        while (
            next_process < len(processes)
            and processes[next_process].arrival_time <= current_time
        ):
            ready_queue.append(processes[next_process])
            next_process += 1

        # If ready queue is empty
        if not ready_queue:

            current_time = processes[next_process].arrival_time
            continue

        # Get first process
        selected = ready_queue.popleft()

        # Set response time on first execution
        if remaining_time[selected.pid] == selected.burst_time:

            selected.response_time = (
                current_time - selected.arrival_time
            )

        # Execute process
        execution_time = min(
            quantum,
            remaining_time[selected.pid]
        )

        start_time = current_time
        current_time += execution_time

        remaining_time[selected.pid] -= execution_time

        # Add Gantt segment
        gantt_segments.append({
            "Process": selected.pid,
            "Start": start_time,
            "End": current_time
        })

        # Add newly arrived processes
        while (
            next_process < len(processes)
            and processes[next_process].arrival_time <= current_time
        ):
            ready_queue.append(processes[next_process])
            next_process += 1

        # Check completion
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

        else:

            ready_queue.append(selected)

    return completed, gantt_segments

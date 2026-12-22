
from collections import deque


def priority_rr(processes, quantum):

    processes = processes.copy()

    processes.sort(
        key=lambda p: (p.arrival_time, p.pid)
    )

    remaining_time = {
        p.pid: p.burst_time for p in processes
    }

    completed = []
    gantt_segments = []

    current_time = 0
    next_process = 0

    ready_queues = {}

    while len(completed) < len(processes):

        # Add arrived processes to priority queues
        while (
            next_process < len(processes)
            and processes[next_process].arrival_time <= current_time
        ):

            p = processes[next_process]

            if p.priority not in ready_queues:
                ready_queues[p.priority] = deque()

            ready_queues[p.priority].append(p)

            next_process += 1

        # Find available priorities
        available_priorities = [
            priority
            for priority, queue in ready_queues.items()
            if queue
        ]

        # If no process is available
        if not available_priorities:

            current_time = processes[next_process].arrival_time
            continue

        # Select highest priority
        highest_priority = min(available_priorities)

        ready_queue = ready_queues[highest_priority]

        # Select first process in Round Robin queue
        selected = ready_queue.popleft()

        # Set response time on first execution
        if remaining_time[selected.pid] == selected.burst_time:

            selected.response_time = (
                current_time - selected.arrival_time
            )

        # Execute process for one quantum or remaining time
        execution_time = min(
            quantum,
            remaining_time[selected.pid]
        )

        start_time = current_time
        current_time += execution_time

        remaining_time[selected.pid] -= execution_time

        # Add Gantt segment
        if (
            gantt_segments
            and gantt_segments[-1]["Process"] == selected.pid
        ):

            gantt_segments[-1]["End"] = current_time

        else:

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

            p = processes[next_process]

            if p.priority not in ready_queues:
                ready_queues[p.priority] = deque()

            ready_queues[p.priority].append(p)

            next_process += 1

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

        else:

            # Return process to its priority queue
            ready_queues[selected.priority].append(selected)

    return completed, gantt_segments

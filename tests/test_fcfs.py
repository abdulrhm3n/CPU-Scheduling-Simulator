from core.process import Process
from algorithms.fcfs import fcfs

# Create processes
p1 = Process("P1", 0, 5)
p2 = Process("P2", 1, 3)
p3 = Process("P3", 2, 2)

# Run FCFS
processes = fcfs([p1, p2, p3])

# Print results
for p in processes:
    print(f"Process: {p.pid}")
    print(f"Completion Time: {p.completion_time}")
    print(f"Turnaround Time: {p.turnaround_time}")
    print(f"Waiting Time: {p.waiting_time}")
    print("--------------------")
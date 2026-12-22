
from core.process import Process
from algorithms.priority import priority_scheduling

p1 = Process("P1", 0, 5, 3)
p2 = Process("P2", 1, 3, 1)
p3 = Process("P3", 2, 2, 2)

results = priority_scheduling([p1, p2, p3])

print("Priority Scheduling Results")
print("----------------------------")

for p in results:

    print(f"Process: {p.pid}")
    print(f"Completion Time: {p.completion_time}")
    print(f"Turnaround Time: {p.turnaround_time}")
    print(f"Waiting Time: {p.waiting_time}")
    print(f"Response Time: {p.response_time}")
    print("----------------------------")

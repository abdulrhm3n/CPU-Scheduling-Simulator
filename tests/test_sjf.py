
from core.process import Process
from algorithms.sjf import sjf

p1 = Process("P1", 0, 7)
p2 = Process("P2", 2, 4)
p3 = Process("P3", 4, 1)
p4 = Process("P4", 5, 2)

results = sjf([p1, p2, p3, p4])

for p in results:
    print(f"Process: {p.pid}")
    print(f"Completion Time: {p.completion_time}")
    print(f"Turnaround Time: {p.turnaround_time}")
    print(f"Waiting Time: {p.waiting_time}")
    print("--------------------")

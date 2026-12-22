
from core.process import Process
from algorithms.rr import rr

p1 = Process("P1", 0, 5)
p2 = Process("P2", 0, 3)
p3 = Process("P3", 0, 1)

quantum = 2

results, gantt = rr(
    [p1, p2, p3],
    quantum
)

print("Round Robin Results")
print("--------------------")

for p in results:

    print(f"Process: {p.pid}")
    print(f"Completion Time: {p.completion_time}")
    print(f"Turnaround Time: {p.turnaround_time}")
    print(f"Waiting Time: {p.waiting_time}")
    print(f"Response Time: {p.response_time}")
    print("--------------------")

print("Gantt Chart")

for segment in gantt:

    print(
        f'{segment["Process"]}: '
        f'{segment["Start"]} - {segment["End"]}'
    )


from core.process import Process
from algorithms.priority_preemptive import priority_preemptive

p1 = Process("P1", 0, 7, 3)
p2 = Process("P2", 2, 4, 1)
p3 = Process("P3", 3, 2, 2)

results, gantt = priority_preemptive([p1, p2, p3])

print("Priority Preemptive Results")
print("---------------------------")

for p in results:

    print(f"Process: {p.pid}")
    print(f"Completion Time: {p.completion_time}")
    print(f"Turnaround Time: {p.turnaround_time}")
    print(f"Waiting Time: {p.waiting_time}")
    print(f"Response Time: {p.response_time}")
    print("---------------------------")

print("Gantt Chart")

for segment in gantt:

    print(
        f'{segment["Process"]}: '
        f'{segment["Start"]} - {segment["End"]}'
    )

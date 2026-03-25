class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.at = arrival_time
        self.bt = burst_time
        self.wt = 0
        self.tat = 0


# ---------------- FCFS ----------------
def fcfs(processes):
    processes.sort(key=lambda x: x.at)

    time = 0
    for p in processes:
        if time < p.at:
            time = p.at
        p.wt = time - p.at
        time += p.bt
        p.tat = p.wt + p.bt

    return processes


# ---------------- SJF ----------------
def sjf(processes):
    processes.sort(key=lambda x: (x.at, x.bt))
    time = 0
    completed = []

    while processes:
        ready = [p for p in processes if p.at <= time]

        if not ready:
            time += 1
            continue

        ready.sort(key=lambda x: x.bt)
        p = ready[0]
        processes.remove(p)

        p.wt = time - p.at
        time += p.bt
        p.tat = p.wt + p.bt

        completed.append(p)

    return completed


# ---------------- ROUND ROBIN ----------------
def round_robin(processes, quantum):
    queue = processes[:]
    time = 0
    remaining_bt = {p.pid: p.bt for p in processes}
    completed = []

    while queue:
        p = queue.pop(0)

        if remaining_bt[p.pid] > quantum:
            time += quantum
            remaining_bt[p.pid] -= quantum
            queue.append(p)
        else:
            time += remaining_bt[p.pid]
            p.wt = time - p.bt - p.at
            p.tat = p.wt + p.bt
            remaining_bt[p.pid] = 0
            completed.append(p)

    return completed


# ---------------- DISPLAY ----------------
def display(processes):
    print("\nPID\tAT\tBT\tWT\tTAT")
    total_wt = 0
    total_tat = 0

    for p in processes:
        total_wt += p.wt
        total_tat += p.tat
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.wt}\t{p.tat}")

    print("\nAverage Waiting Time:", total_wt / len(processes))
    print("Average Turnaround Time:", total_tat / len(processes))


# ---------------- MAIN ----------------
if __name__ == "__main__":
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        at = int(input(f"Arrival time for P{i+1}: "))
        bt = int(input(f"Burst time for P{i+1}: "))
        processes.append(Process(i+1, at, bt))

    print("\nChoose Algorithm:")
    print("1. FCFS")
    print("2. SJF")
    print("3. Round Robin")

    choice = int(input("Enter choice: "))

    if choice == 1:
        result = fcfs(processes)

    elif choice == 2:
        result = sjf(processes)

    elif choice == 3:
        quantum = int(input("Enter Time Quantum: "))
        result = round_robin(processes, quantum)

    else:
        print("Invalid choice")
        exit()

    display(result)
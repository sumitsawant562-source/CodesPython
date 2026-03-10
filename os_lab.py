class processes:
    def __init__(self, pid, at, bt, ct):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.ct = ct
        self.tat = self.ct - self.at
        self.wt = self.tat - self.bt

    def get(self):
        print(f"P{self.pid + 1}\t{self.at}\t{self.bt}\t{self.ct}\t{self.tat}\t{self.wt}")

    def turn_around_time(self):
        return self.tat

    def waiting_time(self):
        return self.wt


num = int(input("Enter the Number of Processes : "))
temp = []
ct = 0

for i in range(num):
    print(f"Process {i}")
    at = int(input("Enter Arrival Time : "))
    bt = int(input("Enter Burst Time : "))
    temp.append((i, at, bt, i))
    print()

temp.sort(key=lambda x: (x[1], x[3]))

l = []

for pid, at, bt, _ in temp:
    if ct < at:
        ct = at
    ct += bt
    l.append(processes(pid, at, bt, ct))

avg_tat = 0
avg_wt = 0

print("PID\tAT\tBT\tCT\tTAT\tWT")
l.sort(key=lambda p: p.pid)

for process in l:
    process.get()

for process in l:
    avg_tat += process.turn_around_time()
    avg_wt += process.waiting_time()

print()
print(f"Average turn around time : {avg_tat / num}")
print(f"Average waiting time : {avg_wt / num}")
# <!DOCTYPE SHORTEST REMAINING TIME FIRST>
# needed to add: exception catchers (maybe)
from os import system
modes = {1: "FIRST COME FIRST SERVE", 
         2: "SHORTEST JOB FIRST", 
         3: "SHORTEST REMAINING TIME FIRST", 
         4: "ROUND ROBIN ALGORITHM", 
         5: "NONE-PREEMPTIVE PRIORITY SCHEDULING", 
         6: "PREEMPTIVE PRIORITY SCHEDULING"}

def ribbon(inputstr):
    print("=" * 50) 
    print(inputstr.center(50))
    print("=" * 50, end="\n\n") 


def simulate_cpu_schedule(processes, mode, quantum_limit = 0):
    
    # Creates split dictionaries for arrival times and burst times (sorts them as well)
    arrival_times = {key: value[0] for key, value in sorted(processes.items(), key=lambda item: item[1][0])}
    burst_times = {key: value[1] for key, value in sorted(processes.items(), key=lambda item: item[1][1])}
    if mode == 5 or mode == 6:
        priority_numbers = {key: value[2] for key, value in sorted(processes.items(), key=lambda item: item[1][2])}

    # Initializes dictionaries and variables
    waiting_times = {key: 0 for key in processes.keys()}    
    turnaround_times = {key: 0 for key in processes.keys()}
    waitlist = []
    switch = False
    current_process = "IDLE"
    process_time = 0
    burst_total = sum(burst_times.values())

    # gantt chart format : PROCESS_COUNT: [PROCESS_ID, START_TIME, process_time]
    gantt_chart = {}
    gantt_ctr = 0
    start_time = 0

    # ong please
    need_shorthair_polsci_slash_arki_chinita_gf = True
    while need_shorthair_polsci_slash_arki_chinita_gf:

        # checks for process arrivals and checks if process queue is empty
        for key, value in arrival_times.items():
            if value == process_time:
                if current_process == "IDLE":
                    # checks for idle times
                    if process_time > 0:
                        gantt_chart[gantt_ctr] = [current_process, start_time, process_time]
                        gantt_ctr += 1
                    current_process = key
                    start_time = process_time
                    if mode == 4:
                        quantum_runtime = 0
                else: 
                    waitlist.append(key)
                    # sorts the waitlist by burst time (SJF and SRTF) or by priority number (NPPS and PPS)
                    if mode == 2 or mode == 3:
                        waitlist= sorted(waitlist, key=lambda value: burst_times[value])
                    elif mode == 5 or mode == 6:
                        waitlist= sorted(waitlist, key=lambda value: priority_numbers[value])

        if mode == 3 or mode == 6 or mode == 4:
            if len(waitlist) > 0 and burst_times[current_process] > 0:
                #checks for interruptions based on burst time (SRTF), priority numbers (PPS)
                if mode == 3:
                    if burst_times[current_process] > burst_times[waitlist[0]]:
                        switch = True
                elif mode == 6:
                    if priority_numbers[current_process] > priority_numbers[waitlist[0]]:
                        switch = True
                elif mode == 4: 
                    if quantum_runtime == quantum_limit:
                        switch = True
                
                # performs interruptions
                if switch == True: 
                    # ends current process and adds it to waitlist
                    if start_time < process_time:
                        gantt_chart[gantt_ctr] = [current_process, start_time, process_time]
                        gantt_ctr += 1
                    waitlist.append(current_process)
                    if mode == 3:
                        waitlist = sorted(waitlist, key=lambda value: burst_times[value])
                    elif mode == 6:
                        waitlist = sorted(waitlist, key=lambda value: priority_numbers[value])
                    elif mode == 4:
                        quantum_runtime = 0
                    # starts new process
                    current_process = waitlist[0]
                    start_time = process_time
                    waitlist.remove(current_process)

        # increments and decrements
        process_time += 1
        if current_process != "IDLE":
            burst_times[current_process] -= 1
            turnaround_times[current_process] += 1
            for process in waitlist:
                waiting_times[process] += 1
                turnaround_times[process] += 1
            if mode == 4:
                quantum_runtime += 1

        # checks if current process is finished and adds new running process
        if current_process != "IDLE" and burst_times[current_process] == 0:
            gantt_chart[gantt_ctr] = [current_process, start_time, process_time]
            gantt_ctr += 1
            if len(waitlist) > 0:
                current_process = waitlist[0]
                start_time = process_time
                waitlist.remove(current_process)
                if mode == 4:
                    quantum_runtime = 0
            # starts idle time if waitlist is empty
            else: 
                current_process = "IDLE"
                start_time = process_time

        # checks for function completion
        burst_total = sum(burst_times.values())
        if burst_total == 0:
            break
        else: 
            burst_total = 0

    return gantt_chart, waiting_times, turnaround_times


processlist = {}
ribbon("CPU SCHEDULING SIMULATION")
n = int(input("Number of processes: "))
print()
print(f"""Select the mode for simulation: 
    [1] First Come First Serve (FCFS)
    [2] Shortest Job First (SJF)
    [3] SRTF Shortest Remaining Time First (SRTF)
    [4] Round Robin Algorithm (RR)
    [5] None-Preemptive Priority Scheduling (NPPS)
    [6] Preemptive Priority Scheduling (PPS)
""")
mode = int(input("Mode: "))

system("cls")
ribbon(modes[mode])

if mode == 4:
    quantum_time = int(input("Quantum Time: "))
print()
for i in range(n):
    at = int(input(f"P{i+1} Arrival Time: "))
    bt = int(input(f"P{i+1} Burst Time: "))
    if mode == 5 or mode == 6:
        pr = int(input(f"P{i+1} Priority Number: "))
        processlist[f"P{i+1}"] = [at, bt, pr]
    else:
        processlist[f"P{i+1}"] = [at, bt]
    print()
print("Processes: ")
print(f"|{'Processes'.center(20)}|{'Arrival Times'.center(20)}|{'Burst Times'.center(20)}|", end="")
if mode == 5 or mode == 6:
    print(f"{'Priority Numbers'.center(20)}", end="")
print()
for key, value in processlist.items():
    print(f"|{str(key).center(20)}|{str(value[0]).center(20)}|{str(value[1]).center(20)}|", end="")
    if mode == 5 or mode == 6:
        print(f"{str(value[2]).center(20)}|", end="")
    print()

if mode == 4:
    gantt_values, waiting_times, turnaround_times = simulate_cpu_schedule(processlist, mode, quantum_time)
else: 
    gantt_values, waiting_times, turnaround_times = simulate_cpu_schedule(processlist, mode)

print("\n")
print("Processes: ")
print(f"|{'Processes'.center(20)}|{'Waiting Times'.center(20)}|{'Turnaround Times'.center(20)}|")
print()
# for index in range(len(processlist)):
#     print(f"|{str(processlist[index]).center(20)}|{str(waiting_times[index][0]).center(20)}|{str(turnaround_times[index][0]).center(20)}|")

print(f"Waiting Times: {waiting_times}")
print(f"Turnaround Times: {turnaround_times}")
print(f"GANTT CHART: {gantt_values}\n")
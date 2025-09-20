# Process Set up = {Process_ID : [Arrival_Time, Burst_Time, Priority]}
process = {"Process_1": [0, 3, 2], "Process_2": [2, 5, 6], "Process_3": [1, 4, 3], "Process_4": [4, 2, 5], "Process_5": [5, 4, 4]}

def generating_Gantt_Chart(listOfProcess):
    prep_forGantt = {}
    memory_Queue = []

    #Sorting the processes base on the Arrival time of the processes (Lowest to highest arrival time)
    sortedProcess = dict(sorted(listOfProcess.items(),key=lambda item: item[1][0])) 

    #Assigning the burst time of the first process as the startTime
    startTime = sortedProcess["Process_1"][1] 
    
    #Adding the lesser arrival time in the Memory Queue
    memory_Queue.append((list(next(iter(sortedProcess.items()))))) 

    #Item to be remove in the list of process
    del sortedProcess[f"{next(iter(sortedProcess))}"] 

    
    for i in range(len(listOfProcess)):
        for key, value in list(sortedProcess.items()):

            #Checking for the remaining processes that is lower the the burst time of the first process.
            if (startTime > value[0]): 

                #Adding the process to the memory queue
                memory_Queue.append(list((key, value))) 

                #Removing the process to the sortedProcess 
                sortedProcess.pop(key)
                
        #ADding the process to the gantt chart with it's Arrival time and End Time(respectively)        
        prep_forGantt[memory_Queue[0][0]] = [startTime - memory_Queue[0][1][1], startTime] 
        
        #Removing the first element in the memory queue
        memory_Queue.pop(0) 

        #Sorting the memory queue base on the priority level
        memory_Queue = sorted(memory_Queue,key=lambda item: item[1][2]) 

         #Adding the burst time in the startTime
        if (len(memory_Queue) != 0):
            startTime+=memory_Queue[0][1][1]
        else:
            pass
    return prep_forGantt

def computing_WT_and_TT(gantt_chart, given_list_of_process):    
    waiting_Time_and_turn_around_time = {}

     #Sorting the Process base on the Process_ID Number
    sorted_gantt = dict(sorted(gantt_chart.items(), key=lambda item: int(item[0].split('_')[1])))
    
    for i in range(len(given_list_of_process)):

        #Subtracting Start time and End Time
        calculating_waiting_time = list(sorted_gantt.items())[i][1][0] - list(given_list_of_process.items())[i][1][0] 
        
        #Adding Waiting Time and Burst Time
        calculating_turn_around_time = calculating_waiting_time + list(given_list_of_process.items())[i][1][1] 

        #Adding the result to a dictionary
        waiting_Time_and_turn_around_time[list(given_list_of_process.items())[i][0]] = [calculating_waiting_time, calculating_turn_around_time] 
    return waiting_Time_and_turn_around_time

if __name__ == "__main__":
    print(f'Gantt -> {generating_Gantt_Chart(process)}')
    print(f'Process ID, Waiting Time and Turn Around Time (Respectively) -> {computing_WT_and_TT(generating_Gantt_Chart(process), process)}')
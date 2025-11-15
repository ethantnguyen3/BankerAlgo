# Used ChatGPT to identify source of error/bug (came from how I was initalizing Need variable).  I implemented tempList to gather each row of Need matrix before appending to Need.
def CalculateNeedMatrix(Allocation, MaxNeed):
    Need = []
    for i in range(NumberOfProcesses):
        tempList = []
        n = i
        for j in range(NumberOfResources):
            #print(f'{MaxNeed[i][j]} - {Allocation[i][j]} = {MaxNeed[i][j] - Allocation[i][j]}', end=' | ') # The print statements checks for any bugs 
            tempList.append(MaxNeed[i][j] - Allocation[i][j]) # Calculates Need for each value and appends to a temp list, which acts as a row for Need
            #Need[i][j] = MaxNeed[i][j] - Allocation[i][j]
            
        Need.append(tempList) # Row is appended to need matrix
        print(f"P{n+1}: ", Need[i])
           
    return Need # if called to print, will print the whole matrix.
# Processes regular list, Allocation matrix, MaxNeed matrix, Available resources is a list of sum of total instances minus total allocated instances for the 5 processes
def SafetyAlgorithm(Processes, Allocation, Need, Available): 
    
    # Initialize
    work = Available.copy()
    finish = [False] * len(Processes) # Size n, one per process
    safeSequence = []
    
    # Loop until no more processes can be added to safe sequence
    while False in finish: 
        found = False
        # Try to find an unfinished process that can complete
        for i in range(NumberOfProcesses):
            if finish[i] == False:
                print(f"Finish ({Processes[i]}): ", finish[i], end = " --> ")
                # Check if this process can be allocated needed resources
                canAllocate = True
                
                for j in range(NumberOfResources):
                    if Need[i][j] > work[j]:
                        canAllocate = False
                        break
                    
                
                
                # If process can complete
                if canAllocate == True: 
                    print(f"Need <= work --> {Need[i][j]} <= {work[j]}")
                    # Add to safe sequence
                    safeSequence.append(Processes[i]) 
                    print(Processes[i], end = ":\n")
                    # Mark as finished
                    finish[i] = True
                    
                    # Release resources
                    for j in range(NumberOfResources):
                        work[j] = work[j] + Allocation[i][j]
                        print("Work: ", work[j])
                    
                    found = True
                    print(f"Finish({Processes[i]}): ", finish[i])
                    break
                
            
        
        
        # If no process could be found, system is unsafe
        if found == False:
            return (False, [])
       
    
    
    # System is in a safe state
    return (True, safeSequence) 

# Runs Bankers Algorithm by first calculating Need before moving on to Safety Algo
def BankersAlgorithm(Processes, Allocation, MaxNeed, Available):
    # Calculate need matrix
    Need = CalculateNeedMatrix(Allocation, MaxNeed)
    
    # Run the safety algorithm
    return SafetyAlgorithm(Processes, Allocation, Need, Available)

if __name__ == "__main__": 
    
    Processes = ['P1', 'P2', 'P3', 'P4', 'P5']   # Can change how many processes
    NumberOfProcesses = len(Processes)
    NumberOfResources = 3 # Default is 3 but can change how many resources
    
    # Allocation and Max Need from P1 - P5, can be adjusted if needed
    Allocation = [ [0, 1, 0],      
                [2, 0, 0],      
                [3, 0, 2],    
                [2, 1, 1],    
                [0, 0, 2] ]   
    MaxNeed = [ [7, 5, 3],    
                [3, 2, 2],    
                [9, 0, 2],    
                [2, 2, 2],    
                [4, 3, 3] ]   # 
    Available = [4, 2, 3]
    #Need = CalculateNeedMatrix(Allocation, MaxNeed)
    found, safeSequence = BankersAlgorithm(Processes, Allocation, MaxNeed, Available) # Calculates Need and produces trace, verdict, and sequence if safe
    
    # Verdict and sequence depending on if safe
    if found:
        print("Verdict: SAFE - Resource Granted") 
        print("Sequence: ", safeSequence)  
    else: 
        print("Verdict: UNSAFE - Resource Denied")
    




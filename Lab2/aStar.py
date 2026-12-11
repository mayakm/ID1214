# STRIPS operator Move(block, fromWhat, toWhat):
#   Preconditions: on(block, positionBeforeMove), clear(block), clear(positionAfterMove)
#   Delete effects: on(block, positionBeforeMove), clear(positionAfterMove)
#   Add effects: on(block, positionAfterMove), clear(positionBeforeMove)
initialState = frozenset({
    ("on", "a", "b"),
    ("on", "b", "c"),
    ("on", "c", "Floor1"),
    ("clear", "a"),
    ("clear", "Floor2"),
    ("clear", "Floor3")
})

goalState = frozenset({
    ("on", "a", "b"),
    ("on", "b", "c"),
    ("on", "c", "Floor3"),
    ("clear", "a"),
    ("clear", "Floor1"),
    ("clear", "Floor2")
})

# Finds which floor the block to move is currently positioned on
# returns the floor
def findFloor(goalBlock, state):
    for tuple in state:
        if tuple[0] == "on" and tuple[1] == goalBlock: 
            if tuple[2].startswith("Floor"):
                return tuple[2]
            else:
                return findFloor(tuple[2], state)

# Applies the add and delete effects of Move and returns the new state i.e.
# it creates a potential state by adding new tuples and removing the changed ones
def addPotentialState(state, moveToTuple, block):
        nextState = set(state)
        nextState.add(("on", block, moveToTuple[1])) # add effect: on(block, positionAfterMove)
        nextState.remove(moveToTuple) # delete effect: clear(positionAfterMove)
        
        for moveFromTuple in state:
            if moveFromTuple[0] == "on" and moveFromTuple[1] == block: # precondition: on(block, positionBeforeMove)
                nextState.add(("clear", moveFromTuple[2])) # add effect: clear(positionBeforeMove)
                nextState.remove(moveFromTuple) # delete effect: on(block, positionBeforeMove)
                
        return frozenset(nextState)

# Finds available moves for a block to a given floor
def findNextState(floor, block, state):
    for tuple in state:             #blocks can only move to clear positions
        if tuple[0] == "clear":     # precondition: clear(positionAfterMove), 
                                    # if a floor is clear all blocks can move there
            if tuple[1] == floor:
                return addPotentialState(state, tuple, block)
        
            else:                    #if a block is clear only allowed blocks can move there
                if block < tuple[1] and findFloor(tuple[1], state) == floor:
                    return addPotentialState(state, tuple, block)

# Calculates heuristic        
def heuristic(state):
    distance = 0
    for block in ["a", "b", "c"]:
        floor = findFloor(block, state)
        distance += (3 - int(floor[-1]))
    return distance

#check if goalstate function 
def isGoalState(state):
    return state == goalState

    
def successor(state):
    #finds all potential sucessor states
    potentialStates = []
    #allowed neighbors to move to for each floor
    neighbours = {"Floor1" : ["Floor2"],
                  "Floor2" : ["Floor1", "Floor3"],
                  "Floor3" : ["Floor2"]}
    
    for block in ["a", "b", "c"]:
        if("clear", block) not in state: # precondition: clear(block), only clear blocks can move
            continue
        
        floor = findFloor(block, state)  #find which floor the block is on
        for neighbour in neighbours[floor]: #is there a possible move for the block to the neighbor floor
            nextState = findNextState(neighbour, block, state)
            #add potential next states
            if nextState is not None:
                potentialStates.append((nextState)) 
        
    return potentialStates

def aStar(start, goal):
    #initilize temporary structures
    openList = [start]
    closedList = []
    g = {start: 0}
    
    currentState = start 

    while(currentState != goal):
        currentState = min(openList, key=lambda x: g[x] + heuristic(x)) #find the state with smallest f(n)
    
        openList.remove(currentState) 
        if isGoalState(currentState): 
            break
        
        closedList.append(currentState) #add as visited state
        
        possibleNextStates = successor(currentState) #find next possible states
        for nextState in possibleNextStates:
            if nextState in closedList: #discard if the state has already been visited
                continue
                
            #add to g dict 
            tempG = g[currentState] + 1 
            if nextState not in g or tempG < g[nextState]: #update old value
                g[nextState] = tempG
            
            if nextState not in openList:  #add
                openList.append(nextState)
        
    #build whole plan
    plan = []
    
    prev = None
    for state in g: 
        if prev is not None:
            difference = state.difference(prev)  #difference between prev and next state
            for move in difference: 
                if move[0] == "on":
                    plan.append(f"{move[1]} moves to {move[2]}") #the move is the state where a block is on another or a floor
        prev = state
        
    return plan
  

def main():
    plan = aStar(initialState, goalState)
    
    print("Final plan: ")
    for state in plan:
        print(state)
    print(f"Total moves: {len(plan)}")


main()
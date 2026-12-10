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
    ("clear", "a")
    ("clear", "Floor1"),
    ("clear", "Floor2")
})

previousStates = []

def findFloor(goalBlock, state):
    #Find which floor the block to move is on
    #returns the floor
    for tuple in state:
        if tuple[0] == "on" and tuple[1] == goalBlock: 
            if tuple[2].startsWith("Floor"):
                return tuple[2]
            else:
                return findFloor(tuple[2], state)

def addPotentialState(state, moveToTuple, block):
        #Creates a potential state by adding new tuples and removing the changed ones
        nextState = set(state)
        nextState.add(("on", block, moveToTuple[1]))
        nextState.remove(moveToTuple)
        
        for moveFromTuple in state:
            if moveFromTuple[0] == "on" and moveFromTuple[1] == block:
                nextState.add("clear", moveFromTuple[2])
                nextState.remove(moveFromTuple)
                
        return frozenset(nextState)

def findNextState(floor, block, state):
    for tuple in state:
        if tuple[0] == "clear":
            if tuple[1] == floor:
                return addPotentialState(state, tuple, block)
        
            else:
                if block < tuple[1] and findFloor(tuple[1]) == floor:
                    return addPotentialState(state, tuple, block)
            
# successor function (vilka är neighbour states)
def successor(state):
    potential_states = []
    neighbours = {"Floor1" : ["Floor2"],
                  "Floor2" : ["Floor1", "Floor3"],
                  "Floor3" : ["Floor2"]}
    #check legal moves?
    for block in ["a", "b", "c"]:
        if("clear", block) not in state:
            continue
        #if clear
        floor = findFloor(block, state)
        for neighbour in neighbours[floor]:
            nextState = findNextState(neighbour, block, state)
            if nextState is not None:
                potential_states.append((block, neighbour, nextState)) #om vi vill spara vilket block och var den flyttas
        
    return potential_states

#A* functions 



#check if goalstate function 
def isGoalState(state):
    return state == goalState
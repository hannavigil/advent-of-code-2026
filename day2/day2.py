waypointOrder = ["r", "o", "y", "g", "b", "v"]
def getProgram():
    f = open("day_2_input.txt", "r")
    return f.read()

desiredOrder = ["r", "v", "b", "g", "y", "o"]
def rearrangeProgram(program):
    sortedPts = sorted(program, key = lambda s: desiredOrder.index(s))
    return sortedPts


def getDistance(program):

    waypointLength = len(waypointOrder)
    position = 0
    distance = 0
    for char in program:
        newIdx = waypointOrder.index(char)
        if (newIdx <= position):
            remainingInCurrent = waypointLength - position
            distance += remainingInCurrent + newIdx
        else:
            distance += newIdx - position
        position = newIdx

    return distance

program = getProgram()
print (getDistance(program))
rearranged = rearrangeProgram(program)
print ("rearranged " + str(rearranged))
print (getDistance(rearranged))
            

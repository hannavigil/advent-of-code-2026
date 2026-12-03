from itertools import islice

def getSortedCounts(idsList):
    counts = {}
    for idItem in idsList:
        if idItem in counts:
            counts[idItem] = counts[idItem]+1
        else:
            counts[idItem] = 1

    return counts

def getTop3Combined(counts):
    data = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
    first3 = dict(islice(data.items(), 3))
    result = 1
    for item in first3:
        result *= item

    return result

def getBottom3Combined(counts):
    data = dict(sorted(counts.items(), key=lambda item: item[1]))
    last3 = dict(islice(data.items(), 3))
    result = 1
    for item in last3:
        result *= item

    return result
    

def getIds():
    idsList = []
    f = open("day_1_input.txt", "r")
    for line in f:
        idsList.append(int(line))
    return idsList

input = getIds()
counts = getSortedCounts(input)
print("Top 3: " + str(getTop3Combined(counts)))
print("Bottom 3: " + str(getBottom3Combined(counts)))

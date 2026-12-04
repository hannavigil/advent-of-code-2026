from itertools import combinations

def getMap():
    forestMap = []
    f = open("day_3_input.txt", "r")
    for line in f:
        forestMap.append(list(line))
    return forestMap

treeMarker = "#"

def getAllTreeIndices(forestMap):
    treeIndices = []
    for row in forestMap:
        treeIndicesForRow = [i for i, x in enumerate(row) if x == treeMarker]
        treeIndices.append(treeIndicesForRow)
    return treeIndices

def getAllTreePoints(forestMap):
    treeIndices = getAllTreeIndices(forestMap)
    treePoints = []
    for rowIdx, row in enumerate(treeIndices):
        for treeIdx in row:
            point = (treeIdx, rowIdx)
            treePoints.append(point)

    return treePoints

# Assume data has rows of equal length
def countSquares(forestMap):
    squareCount = 0
    treeIndices = getAllTreeIndices(forestMap)
    for rowIdx, row in enumerate(forestMap):
        treeIndicesForRow = treeIndices[rowIdx]
        if len(treeIndicesForRow) < 2:
            continue
        # Given 2 points in a square as the edge, we can find the other 2 points
        # So check for a square for every pair of trees in a row

        pairs = list(combinations(treeIndicesForRow, 2))
        for pair in pairs:
            tree = pair[0]
            tree2 = pair[1]
            sideDistance = tree2 - tree
            possibleRow = rowIdx + sideDistance
            if (possibleRow < len(forestMap)):
                possibleTree3 = forestMap[possibleRow][tree]
                possibleTree4 = forestMap[possibleRow][tree2]
                if (possibleTree3 == treeMarker and possibleTree4 == treeMarker):
                    squareCount+= 1
    return squareCount


def countAllSquares(forestMap):
    squareCount = 0
    treePoints = getAllTreePoints(forestMap)
    pairs = list(combinations(treePoints, 2))

    rowLen = len(forestMap[0])
    mapLen = len(forestMap)
    
    for pair in pairs:
        # Given 2 points diagonally in a square, we know what the other 2 points must be
        # So check for a square for every pair of trees. Do not count a square twice
        tree1Point = pair[0]
        tree2Point = pair[1]

        tree1X = tree1Point[0]
        tree1Y = tree1Point[1]
        tree2X = tree2Point[0]
        tree2Y = tree2Point[1]

        tree3 = ((tree1X + tree2X - tree1Y + tree2Y)/2, (tree1Y + tree2Y + tree1X - tree2X)/2)
        tree4 = ((tree1X + tree2X + tree1Y - tree2Y)/2, (tree1Y + tree2Y - tree1X + tree2X)/2)

        if not tree3[0].is_integer() or not tree3[1].is_integer() or not tree4[0].is_integer() or not tree4[1].is_integer():
            continue

        tree3X = int(tree3[0])
        tree3Y = int(tree3[1])
        tree4X = int(tree4[0])
        tree4Y = int(tree4[1])

        isTree3XValid = tree3X < rowLen and tree3X >= 0
        isTree3YValid = tree3Y < mapLen and tree3Y >= 0
        isTree4XValid = tree4X < rowLen and tree4X >= 0
        isTree4YValid = tree4Y < mapLen and tree4Y >= 0

        if not isTree3XValid or not isTree3YValid or not isTree4XValid or not isTree4YValid:
            continue
        

        hasTree1 = forestMap[tree3Y][tree3X] == treeMarker
        hasTree2 = forestMap[tree4Y][tree4X] == treeMarker
        if hasTree1 and hasTree2:
            squareCount += 1

    # Counts all the squares by diagonal pairs but each square has 2 unique diagonal pairs, so we should divide by 2
    return squareCount / 2


forestMap = getMap()
print("grid-aligned square count: " + str(countSquares(forestMap)))
print("rotated squares included: " + str(countAllSquares(forestMap)))

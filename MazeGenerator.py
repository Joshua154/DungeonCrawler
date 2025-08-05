import random

#Script by https://github.com/OrWestSide
def generateMaze(height, width):

    def surCells(rand_wall):
        s_cells = 0
        if (maze[rand_wall[0]-1][rand_wall[1]] == 'c'):
            s_cells += 1
        if (maze[rand_wall[0]+1][rand_wall[1]] == 'c'):
            s_cells += 1
        if (maze[rand_wall[0]][rand_wall[1]-1] == 'c'):
            s_cells +=1
        if (maze[rand_wall[0]][rand_wall[1]+1] == 'c'):
            s_cells += 1

        return s_cells

    wall = 'w'
    cell = 'c'
    unvisited = 'u'
    maze = []

    for i in range(0, height):
        line = []
        for j in range(0, width):
            line.append(unvisited)
        maze.append(line)

    starting_height = int(random.random()*height)
    starting_width = int(random.random()*width)
    if (starting_height == 0):
        starting_height += 1
    if (starting_height == height-1):
        starting_height -= 1
    if (starting_width == 0):
        starting_width += 1
    if (starting_width == width-1):
        starting_width -= 1

    maze[starting_height][starting_width] = cell
    walls = []
    walls.append([starting_height - 1, starting_width])
    walls.append([starting_height, starting_width - 1])
    walls.append([starting_height, starting_width + 1])
    walls.append([starting_height + 1, starting_width])

    maze[starting_height-1][starting_width] = 'w'
    maze[starting_height][starting_width - 1] = 'w'
    maze[starting_height][starting_width + 1] = 'w'
    maze[starting_height + 1][starting_width] = 'w'

    while (walls):
        rand_wall = walls[int(random.random()*len(walls))-1]
        if (rand_wall[1] != 0):
            if (maze[rand_wall[0]][rand_wall[1]-1] == 'u' and maze[rand_wall[0]][rand_wall[1]+1] == 'c'):
                s_cells = surCells(rand_wall)

                if (s_cells < 2):
                    maze[rand_wall[0]][rand_wall[1]] = 'c'
                    if (rand_wall[0] != 0):
                        if (maze[rand_wall[0]-1][rand_wall[1]] != 'c'):
                            maze[rand_wall[0]-1][rand_wall[1]] = 'w'
                        if ([rand_wall[0]-1, rand_wall[1]] not in walls):
                            walls.append([rand_wall[0]-1, rand_wall[1]])


                    if (rand_wall[0] != height-1):
                        if (maze[rand_wall[0]+1][rand_wall[1]] != 'c'):
                            maze[rand_wall[0]+1][rand_wall[1]] = 'w'
                        if ([rand_wall[0]+1, rand_wall[1]] not in walls):
                            walls.append([rand_wall[0]+1, rand_wall[1]])

                    if (rand_wall[1] != 0):	
                        if (maze[rand_wall[0]][rand_wall[1]-1] != 'c'):
                            maze[rand_wall[0]][rand_wall[1]-1] = 'w'
                        if ([rand_wall[0], rand_wall[1]-1] not in walls):
                            walls.append([rand_wall[0], rand_wall[1]-1])
                

                for wall in walls:
                    if (wall[0] == rand_wall[0] and wall[1] == rand_wall[1]):
                        walls.remove(wall)

                continue

        if (rand_wall[0] != 0):
            if (maze[rand_wall[0]-1][rand_wall[1]] == 'u' and maze[rand_wall[0]+1][rand_wall[1]] == 'c'):

                s_cells = surCells(rand_wall)
                if (s_cells < 2):
                    maze[rand_wall[0]][rand_wall[1]] = 'c'
                    if (rand_wall[0] != 0):
                        if (maze[rand_wall[0]-1][rand_wall[1]] != 'c'):
                            maze[rand_wall[0]-1][rand_wall[1]] = 'w'
                        if ([rand_wall[0]-1, rand_wall[1]] not in walls):
                            walls.append([rand_wall[0]-1, rand_wall[1]])

                    if (rand_wall[1] != 0):
                        if (maze[rand_wall[0]][rand_wall[1]-1] != 'c'):
                            maze[rand_wall[0]][rand_wall[1]-1] = 'w'
                        if ([rand_wall[0], rand_wall[1]-1] not in walls):
                            walls.append([rand_wall[0], rand_wall[1]-1])

                    if (rand_wall[1] != width-1):
                        if (maze[rand_wall[0]][rand_wall[1]+1] != 'c'):
                            maze[rand_wall[0]][rand_wall[1]+1] = 'w'
                        if ([rand_wall[0], rand_wall[1]+1] not in walls):
                            walls.append([rand_wall[0], rand_wall[1]+1])

                for wall in walls:
                    if (wall[0] == rand_wall[0] and wall[1] == rand_wall[1]):
                        walls.remove(wall)
                continue

        if (rand_wall[0] != height-1):
            if (maze[rand_wall[0]+1][rand_wall[1]] == 'u' and maze[rand_wall[0]-1][rand_wall[1]] == 'c'):

                s_cells = surCells(rand_wall)
                if (s_cells < 2):
                    maze[rand_wall[0]][rand_wall[1]] = 'c'
                    if (rand_wall[0] != height-1):
                        if (maze[rand_wall[0]+1][rand_wall[1]] != 'c'):
                            maze[rand_wall[0]+1][rand_wall[1]] = 'w'
                        if ([rand_wall[0]+1, rand_wall[1]] not in walls):
                            walls.append([rand_wall[0]+1, rand_wall[1]])
                    if (rand_wall[1] != 0):
                        if (maze[rand_wall[0]][rand_wall[1]-1] != 'c'):
                            maze[rand_wall[0]][rand_wall[1]-1] = 'w'
                        if ([rand_wall[0], rand_wall[1]-1] not in walls):
                            walls.append([rand_wall[0], rand_wall[1]-1])
                    if (rand_wall[1] != width-1):
                        if (maze[rand_wall[0]][rand_wall[1]+1] != 'c'):
                            maze[rand_wall[0]][rand_wall[1]+1] = 'w'
                        if ([rand_wall[0], rand_wall[1]+1] not in walls):
                            walls.append([rand_wall[0], rand_wall[1]+1])
                for wall in walls:
                    if (wall[0] == rand_wall[0] and wall[1] == rand_wall[1]):
                        walls.remove(wall)
                continue

        if (rand_wall[1] != width-1):
            if (maze[rand_wall[0]][rand_wall[1]+1] == 'u' and maze[rand_wall[0]][rand_wall[1]-1] == 'c'):

                s_cells = surCells(rand_wall)
                if (s_cells < 2):
                    maze[rand_wall[0]][rand_wall[1]] = 'c'
                    if (rand_wall[1] != width-1):
                        if (maze[rand_wall[0]][rand_wall[1]+1] != 'c'):
                            maze[rand_wall[0]][rand_wall[1]+1] = 'w'
                        if ([rand_wall[0], rand_wall[1]+1] not in walls):
                            walls.append([rand_wall[0], rand_wall[1]+1])
                    if (rand_wall[0] != height-1):
                        if (maze[rand_wall[0]+1][rand_wall[1]] != 'c'):
                            maze[rand_wall[0]+1][rand_wall[1]] = 'w'
                        if ([rand_wall[0]+1, rand_wall[1]] not in walls):
                            walls.append([rand_wall[0]+1, rand_wall[1]])
                    if (rand_wall[0] != 0):	
                        if (maze[rand_wall[0]-1][rand_wall[1]] != 'c'):
                            maze[rand_wall[0]-1][rand_wall[1]] = 'w'
                        if ([rand_wall[0]-1, rand_wall[1]] not in walls):
                            walls.append([rand_wall[0]-1, rand_wall[1]])
                for wall in walls:
                    if (wall[0] == rand_wall[0] and wall[1] == rand_wall[1]):
                        walls.remove(wall)
                continue

        for wall in walls:
            if (wall[0] == rand_wall[0] and wall[1] == rand_wall[1]):
                walls.remove(wall)
        
    for i in range(0, height):
        for j in range(0, width):
            if (maze[i][j] == 'u'):
                maze[i][j] = 'w'

    for i in range(0, width):
        if (maze[1][i] == 'c'):
            maze[0][i] = 'c'
            break

    for i in range(width-1, 0, -1):
        if (maze[height-2][i] == 'c'):
            maze[height-1][i] = 'c'
            break

    return(maze)

#By Joshua
def checkIfValide(toCheck, x):
    if (0 <= x < len(toCheck)):
        return True
    else:
        return False

def checkUp(toCheck, i, f):
    if(checkIfValide(toCheck, i + 1) and checkIfValide(toCheck, f) and (toCheck[i + 1][f] != 'c')):
        return True
    else:
        return False

def checkDown(toCheck, i, f):
    if(checkIfValide(toCheck, i - 1) and checkIfValide(toCheck, f) and (toCheck[i - 1][f] != 'c')):
        return True
    else:
        return False

def checkRight(toCheck, i, f):
    if(checkIfValide(toCheck, i) and checkIfValide(toCheck, f + 1) and (toCheck[i][f + 1] != 'c')):
        return True
    else:
        return False

def checkLeft(toCheck, i, f):
    if(checkIfValide(toCheck, i) and checkIfValide(toCheck, f - 1) and (toCheck[i][f - 1] != 'c')):
        return True
    else:
        return False

def beautifyMazeWalls(maze):
    for i in range(0, len(maze)):
        for f in range(0, len(maze[0])):
            if(checkUp(maze, i, f) and checkRight(maze, i, f) and checkDown(maze, i, f) and checkLeft(maze, i, f)):
                maze[i][f] = '╬'
            elif(checkUp(maze, i, f) and checkDown(maze, i, f) and checkLeft(maze, i, f)):
                maze[i][f] = '╣'
            elif(checkUp(maze, i, f) and checkRight(maze, i, f) and checkDown(maze, i, f)):
                maze[i][f] = '╠'
            elif(checkLeft(maze, i, f) and checkRight(maze, i, f) and checkDown(maze, i, f)):
                maze[i][f] = '╦'
            elif(checkUp(maze, i, f) and checkRight(maze, i, f) and checkLeft(maze, i, f)):
                maze[i][f] = '╩'
            elif(checkUp(maze, i, f) and checkRight(maze, i, f)):
                maze[i][f] = '╚'
            elif(checkDown(maze, i, f) and checkRight(maze, i, f)):
                maze[i][f] = '╔'
            elif(checkDown(maze, i, f) and checkLeft(maze, i, f)):
                maze[i][f] = '╗'
            elif(checkUp(maze, i, f) and checkRight(maze, i, f)):
                maze[i][f] = '╝'
            elif(checkUp(maze, i, f) and checkDown(maze, i, f)):
                maze[i][f] = '║'
            elif(checkLeft(maze, i, f) and checkRight(maze, i, f)):
                maze[i][f] = '═'
    return maze

def printMaze(maze):
    class Fore:
        WHITE = '\033[39m'
        GREEN = '\033[32m'
        GREY = '\033[30m'
        BLUE = '\033[34m'
        RED = '\033[31m'

    height = len(maze)
    width = len(maze[0])
    for i in range(0, height):
        for f in range(0, width):
            if maze[i][f] == 'u':
                print(Fore.WHITE, f'{maze[i][f]}', end='\033[0m')
            elif maze[i][f] == 'c':
                print(Fore.GREEN, f'{maze[i][f]}', end='\033[0m')
            elif maze[i][f] == 'X':
                print(Fore.BLUE, f'{maze[i][f]}', end='\033[0m')
            elif maze[i][f] == 'w':
                print(Fore.GREY, f'{maze[i][f]}', end='\033[0m')
            else:
                print(Fore.RED, f'{maze[i][f]}', end='\033[0m')
        print()

def getEntrance(maze):
    for i in range(0, len(maze[0]) - 1):
        if maze[len(maze) - 1][i] == 'c':
            return len(maze) - 1, i

def getExit(maze):
    for i in range(0, len(maze[0]) - 1):
        if maze[0][i] == 'c':
            return 0, i
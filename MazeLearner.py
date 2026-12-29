import numpy as np
import time


Wall = "#"
Space = " "

revisit_Deduction = -1
discovered_Point = 1
wall_Deduction = -2
found_exit = 100

#choices the bot can make
Choices = {"⬅️":(0,-1),
           "➡️":(0,1),
           "⬆️":(-1,0),
           "⬇️":(1,0)}

#gets random choice and value of move
rng = np.random.default_rng()



def Do_RandMove():
    randMove = rng.choice(list(Choices))
    return Choices[randMove], randMove




Q = {(1,1):{"⬅️":0, "➡️":0, "⬆️":0, "⬇️":0}}
bestMovements = {}

def UpdateValues(Row,Col,signal,deduction):

     #turning into int so the debug stuff is nicer
     Row,Col = int(Row),int(Col)
    
     if (Row,Col) not in Q:
          Q[(Row,Col)] = {"⬅️":0, "➡️":0, "⬆️":0, "⬇️":0}

     Q[(Row,Col)][signal] += deduction

def getBestMovement(Movement_Scores,row,col):

     #turning into int so debug looks nicer
     position = (int(row),int(col))


     if position not in Movement_Scores:
          Movement_Scores[position] = {"⬅️":0, "➡️":0, "⬆️":0, "⬇️":0}

     signal = Movement_Scores[position]

     bestMove = max(signal, key=signal.get)

     bestMovements[position] = bestMove
     return Choices[bestMove], bestMove


for i in range(10):
    
    Map = np.array([["#","#","#","#","#","#"],
                ["#","🤖"," "," "," ","#"],
                ["#","#","#"," ","#","#"],
                ["#","#"," "," ","#","#"],
                ["#","#","#"," ","#","#"],
                ["#"," "," "," ","#","#"],
                ["#"," ","#"," "," ","#"],
                ["#"," ","#","#"," ","🚪"],
                ["#","#","#","#","#","#"]])

    reVisitMap = np.array([[0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0],
                        [0,0,0,0,0,0]])


    #finds where the bot is(Only for the row
    #and column number)
    bRow, bCol = np.where(Map == "🤖")
    currentRow = bRow[0]
    currentCol = bCol[0]


    #finds exit
    exitRow, exitCol = np.where(Map == "🚪")

    iterationCount = 0



    for i in range(5000):

        if rng.random() < 0.2:
            (rowMove, colMove), moveDebug = Do_RandMove()
        else:
            (rowMove, colMove), moveDebug = getBestMovement(Q,currentRow,currentCol)

        #gets the future row and col the bot could be
        futureRow = currentRow + rowMove
        futureCol = currentCol + colMove

        visitCount = reVisitMap[futureRow, futureCol]

        print(f"Iteration: {iterationCount}\n")
        iterationCount += 1

        #debugging
        #im converting these into variables bc
        #im too lazy to type it
        currentDebug = f"current Row: {currentRow} current Col: {currentCol}"

        futureDebug = f"future Row: {futureRow} future Col: {futureCol}"
        

        #Checking
        if Map[futureRow,futureCol] == Wall:
            print(moveDebug)
            print(currentDebug)
            print(futureDebug)
            
            
            print("Wall")
            print(iterationCount)

            UpdateValues(currentRow,currentCol,moveDebug, wall_Deduction)

        elif Map[futureRow,futureCol] == ".":
            print(moveDebug)
            print(currentDebug)
            print(futureDebug)
            
            #updates how much the bot has revisited 
            visitCount += 1

            reVisitMap[futureRow, futureCol] = visitCount

            print(iterationCount)
            print(f'Visted {visitCount}')
            

            Map[currentRow,currentCol] = "."
            Map[futureRow, futureCol] = "🤖"

            UpdateValues(currentRow,currentCol,moveDebug, revisit_Deduction)

            currentRow = futureRow
            currentCol = futureCol
            


        elif Map[futureRow, futureCol] == "🚪":
            print("Bot got to the exit!")
            UpdateValues(currentRow,currentCol,moveDebug,found_exit)
            break
            
        else:
            print(moveDebug)
            print(currentDebug)
            print(futureDebug)
            
            Map[currentRow,currentCol] = "."
            Map[futureRow, futureCol] = "🤖"


            UpdateValues(currentRow,currentCol,moveDebug, discovered_Point)
            currentRow = futureRow
            currentCol = futureCol
        time.sleep(0.1)


        for row in Map:
                print(" ".join(row))

    #making it wait so it looks nice
    print("restarting bot..")
    time.sleep(1)
        

print("\n\n\n\n\n--DEBUG--")
print(f"""Revisits 
{reVisitMap}\n""")

print(getBestMovement(Q,currentRow,currentCol))
print(bestMovements)

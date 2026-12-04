# You can remove 'pass' if you written code in the function
# Every exercise must use exception handling: try / except:


# Given class for Exercise 2 - do not change it
class Question:
    def __init__(self, Text, Answer, Points):
        self.__Text = Text
        self.__Answer = Answer
        self.__Points = Points

    def GetText(self):
        return self.__Text

    def GetAnswer(self):
        return self.__Answer

    def GetPoints(self):
        return self.__Points


# Exercise 1
def ReadPlayers(FileName):
    # Write your code here
    players = []
    try:
        f = open(FileName, "r")
        n = f.readline().strip()
        while n != "":
            score = int(f.readline().strip())
            players.append([n, score])
            n = f.readline().strip()
        f.close()
    except:
        print("File not found")
        return []
    return players
    pass


# Exercise 2
def ReadQuestions(FileName):
    # Write your code here
    que=[]
    try:
        f=open(FileName,"r")
        t=f.readline().strip()
        while t != "":
            ans=f.readline().strip()
            points=int(f.readline().strip())
            que.append(Question(t,ans,points))
            t=f.readline().strip()
        f.close()
    except:
        print("File not found")
        return []
    return que

    pass


# Exercise 3
def WritePlayers(FileName, Players):
    # Write your code here
    try:
        f = open(FileName,"w")
        for x in range(len(Players)):
            f.write(Players[x][0]+"\n")
            f.write(str(Players[x][1])+"\n")
        f.close()
    except:
        print("Cannot save")
        return False
    return True
    pass


# Exercise 4
def ReadEmployees(FileName):
    # Write your code here
    people=[]
    try:
        f=open(FileName,"r")
        id=f.readline().strip()
        while id!="":
            pay = float(f.readline().strip())
            temp=f.readline().strip()
            try:
                bonus=float(temp)
                title=f.readline().strip()
            except:
                bonus=0
                title=temp
            people.append([id,pay,title,bonus])
            id=f.readline().strip()
        f.close()
    except:
        print("File not found")
        return []
    return people
    pass

class racegame:
    def __init__(self,run,rd,swim,sd,bike,bd,time):
        self.run=run
        self.rd=rd
        self.swim=swim
        self.sd=sd
        self.bike=bike
        self.bd=bd
        self.time=time
    def choice1(self,Player):
        self.run /= 0.36
        self.rd*=1000
        self.time=self.rd/self.run
        self.run*=self.time
        print(self.run)
        print(f"{Player} has taken {round(self.time)}seconds to complete {self.run} meters ")
        return self.time
    def choice2(self,Player):
        self.swim /= 0.36
        self.sd*=1000
        self.time=self.sd/self.swim
        self.swim*=self.time
        print(f"{Player} has taken {round(self.time)}seconds to complete {self.swim} meters ")
        return self.time
    def choice3(self,Player):
        self.bike /= 0.36
        self.bd*=1000
        self.time=self.bd/self.bike
        self.bike*=self.time
        print(f"{Player} has taken {round(self.time)}seconds to complete {self.bike} meters")
        return self.time
decision=racegame(8,0.8,2,0.3,40,5,1)
print("1 =>if you want to run a distance of 800 meters at a speed of 8 km/hr \n2 =>if you want to swim a distance of 300 meters at a speed of 2km/hr \n3 =>if you want to bike at a speed of 40 km per hr for a distance of 5 kms")
Player1=input("1 => Enter your Name:")
c1=int(input("Enter your Choice:"))
Player2=input("2 =>Enter your Name:")
c2=int(input("Enter your Choice:"))
Player3=input("3 =>Enter your Name:")
c3=int(input("Enter your Choice:"))
if c1 ==1:
    t1 = decision.choice1(Player1)
elif c1==2:
    t1 = decision.choice2(Player1)
else:
    t1 = decision.choice3(Player1)
if c2==1:
    t2 = decision.choice1(Player2)
elif c2==2:
    t2 = decision.choice2(Player2)
else:
    t2=decision.choice3(Player2)
if c3==1:
    t3 = decision.choice1(Player3)
elif c3==2:
    t3 = decision.choice2(Player3)
else :
    t3 = decision.choice3(Player3)
if t1 <= t2 and t1 <= t3:
    print(f"{Player1} is the winner!")
if t2 <= t1 and t2 <= t3:
    print(f"{Player2} is the winner!")
if (t3 <= t1 and t3<= t3):
    print(f"{Player3} is the winner!")
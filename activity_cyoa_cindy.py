# Choose your own adventure
# Cindymo
# 24 sep 2025
import random
import time

print("Welcom to Tom Gold Run")
time.sleep(3)
print("someone is robbing your house!!!!!!")
time.sleep(2)
print("catch him!")

time.sleep(1)
character = input("Choose your character: Tom, Angela, Hank")

gold = random.randint(1, 10)
health = random.randint(1, 10)

print(f"""OK, {character}, here's your starting statistics:
    gold = {gold}
    health = {health}
    """)


g = input("choose your home:wildforest,Hawaiian, berryfarm")

if g == "wildforest":
    print("Tommy's wildforest")
elif g == "Hawaiian":
    print("Hank's Hawaiian")
else:
    print("Angela's Berryfarm")

print("Ok, so now you are all set. You've got your map and character chosen.")
print("3")
time.sleep(2)
print("2")
time.sleep(2)
print("1!")
time.sleep(3)
print("Journeyyyyy Starrrtttss!!!!!!!")
time.sleep(3)
print("a car is speed driving forward, watch out!")
time.sleep(3)
print("you are speed running")
print("Now jump forward the slow car!")

time.sleep(3)
d = input("""Whats your choice?
    choice1 = "jump"
    choice2 = "change racing path."
    choice3 = "hit the obstacle"
    """)

choice1 = "jump"
choice2 = "change racing path."
choice3 = "hit the obstacle"

if d == "1":
    print("You've jumped over the speed car and continue forward!")

elif d == "2":
    print("your crashed!game over")

else:
    print("Tom clipped the car but survived and slowed downn")

    print("You receive a magic box in front where you can get a randoom amount of gold.")
    box = int(input(".choose 1 from 3"))

    boxes = [random.randint(1, 100), random.choice([1, 2]), "bomb!!: Game over."]
    print(f"you get {random.choice(boxes)} ")

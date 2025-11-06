
"cindy"


# Write a McDonald's bot that asks if you want fries with your meal.
# Call it  work-mcdobot.py .
# It should accept  Yes/yes  or  No/no  as inputs, and reply
# If the user inputs anything else, it should repeat back their answer
# and say that it does not understand.

c= input ("would you like a drink?")
if c.lower().strip("!")== "yes":
    print("Here's yur drink")
elif c.lower()=="no":
     print("here is your meal without drink enjoy!")
else:
     print ("enjoy!")

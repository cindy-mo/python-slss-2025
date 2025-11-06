# (String) Methods
# cindy mo
# # 6 Oct
# Ask the user what the weathr is like
weather = input("What's the weather like today?")
if weather.lower().strip("!. ,") == "rainy":
#lower all letter
 #Rainy!
 #Rainy.
 # .strip(rainys)
    print("You should bring an umberlla.")
else:
    print("I see...")

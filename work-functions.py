def  create_mood_message(name: str, mood: str):
    if mood == "happy":
        return(f"Hey {name}, great to see you smiling!")
    elif mood =="sad":
        return (f"I hope your day gets better, {name}.")
    elif  mood =="neutral":
        return (f"Sometimes you have average days, {name}." )
    else:
        return (f"Hi {name}, hope you're having a good day.")

def average_num(num_one: int, num_two: int, num_three: int):
    return (num_one + num_two + num_three) / 3
result = average_num(66, 83, 69)
print(result)

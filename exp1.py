def vaccum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Move Right"
    elif location == "B":
        return "Move Left"

def vaccum_world():

    print("Vaccum Cleaner World")
    location = input("Enter the current location A/B: ").upper()
    status = input("Enter room status (Clean/Dirty): ").capitalize()
    action = vaccum_agent(location, status)
    print("\n Current location: ",location)
    print("Room Status: ",status)
    print("Action Performed: ",action)

vaccum_world()
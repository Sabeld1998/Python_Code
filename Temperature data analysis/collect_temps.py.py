#Get temperature from user with exceptions

def get_temperature(day):
    while True:
        try:
            temperature = float(input(f"Enter temperature for Day {day}: "))
            return temperature
        except ValueError:
            print("Invalid temperature.Please enter a valid temperature.")
#Define temperature rules
def main():
    temperatures = []
    for day in range(1, 8):
        temperature = get_temperature(day)
        temperatures.append(temperature)

    try:
        with open("temperature_values.txt", "w") as file:
            for temperature in temperatures:
                file.write(f"{temperature}\n")
        print("Temperature values saved successfully.")
    except IOError:
        print("Error occurred while saving temperature values to file.")

if __name__ == "__main__":
    main()

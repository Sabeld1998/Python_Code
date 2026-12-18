def read_temperatures(temperature_values):
    temperatures = []
    try:
        with open(temperature_values, "r") as file:
            for line in file:
                temperature = float(line.strip())
                temperatures.append(temperature)
        return temperatures
    except IOError:
        print(f"Error occurred while reading {filename}.")
        return None
    except ValueError:
        print(f"Error: Non-numeric value found in {filename}.")
        return None

def calculate_average(temperatures):
    if temperatures:
        return sum(temperatures) / len(temperatures)
    else:
        return None

def main():
    temperature_values = "temperature_values.txt"
    temperatures = read_temperatures(temperature_values)
    
    if temperatures:
        print("Temperature values from file:")
        for temp in temperatures:
            print(temp)
        
        average_temp = calculate_average(temperatures)
        if average_temp is not None:
            print(f"\nAverage temperature: {average_temp:.2f}")
        else:
            print("No temperature data available.")
    else:
        print("Exiting program due to errors.")

if __name__ == "__main__":
    main()

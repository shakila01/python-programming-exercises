def calculate_distance_traveled(speed: float, time: float) -> float:
    """This function calculates distance traveled.
    :param speed: speed of the car
    :param time: time traveled
    :return: distance traveled
    """
    return speed * time

def calculate_fuel_consumption(distance: float) -> float:
    """This function calculates fuel consumption based on distance.
    :param distance: distance traveled
    :return: consumed fuel
    """
    fuel = 0.8 * distance
    return fuel

def total_fuel_process(speed: float, time: float) -> float:
    """This function calculates total fuel consumption using sub-functions.
    :param speed: speed
    :param time: time
    :return: fuel consumption
    """
    distance = calculate_distance_traveled(speed, time)
    fuel = calculate_fuel_consumption(distance)
    return fuel

consumed_fuel = total_fuel_process(speed=80.0, time=3.5)
print(f"Total Fuel Consumption: {consumed_fuel}")


def make_time_converter(multiplier: int) -> float:
    """
    Higher-order function to configure a time converter with a specific multiplier.

    Args:
        multiplier (int): The value to multiply hours by (e.g., 60 for minutes, 3600 for seconds).

    Returns:
        Callable[[float], float]: A function that converts hours using the stored multiplier.
    """
    def convert(hours: float) -> float:
        """
        Convert hours into another time unit using a closure.

        Args:
            hours (float): The number of hours to convert.

        Returns:
            float: The converted time value.
        """
        return hours * multiplier

    return convert


to_minutes = make_time_converter(60)
to_seconds = make_time_converter(3600)

print(f"2 hours in minutes: {to_minutes(2)} min")
print(f"1.5 hours in minutes: {to_minutes(1.5)} min")
print(f"1 hour in seconds: {to_seconds(1)} sec")
print(f"0.5 hours in seconds: {to_seconds(0.5)} sec")
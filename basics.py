def average_score(*args):
    """Calculate the average of given scores."""
    if not args:
        return 0
    return sum(args) / len(args)

print(average_score())  # Example usage

def describe_pet(name: str, type: str, **kwargs) -> str:
    print(f"Pet Name: {name}")
    print(f"Animal Type: {type}")
    print("Additional Information:")
    for key, value in kwargs.items():
        print(f"    {key}: {value}")

describe_pet("Whiskers", "cat", color="gray", age=3, favorite_food="tuna")
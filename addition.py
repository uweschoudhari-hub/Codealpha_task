# Simple Addition Program

def add(a, b):
    """Add two numbers and return the result"""
    return a + b

def main():
    print("=== Simple Addition Program ===")
    
    try:
        # Get input from user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        # Calculate sum
        result = add(num1, num2)
        
        # Display result
        print(f"\n{num1} + {num2} = {result}")
        
    except ValueError:
        print("Error: Please enter valid numbers!")

if __name__ == "__main__":
    main()
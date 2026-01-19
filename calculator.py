def calculator():
    print("=== Simple Calculator ===")
    print("Operations: +, -, *, /, **")
    print("Type 'exit' to quit\n")
    
    while True:
        try:
            user_input = input("Enter expression (e.g., 10 + 5): ")
            
            if user_input.lower() == 'exit':
                print("Goodbye!")4
                break
            
            result = eval(user_input)
            print(f"Result: {result}\n")
            
        except ZeroDivisionError:
            print("Error: Cannot divide by zero!\n")
        except Exception as e:
            print(f"Invalid input: {e}\n")

if __name__ == "__main__":
    calculator()
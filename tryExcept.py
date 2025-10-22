# try and catch in other languages like JS


def divide_numbers(num1, num2):
    try:
        result = num1 / num2
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except TypeError:
        return "Error: Both inputs must be numbers."
    
    return result
   
        


print(divide_numbers(10,0))  # Should handle division by zero
print(divide_numbers(10, 'a'))  # Should handle type error
print(divide_numbers(10, 2))  # Should return the result
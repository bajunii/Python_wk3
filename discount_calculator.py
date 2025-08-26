def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage
        
    Returns:
        float: The final price after applying discount (if 20% or higher), 
               otherwise the original price
    """
    # Check if discount is 20% or higher
    if discount_percent >= 20:
        # Calculate discount amount
        discount_amount = price * (discount_percent / 100)
        # Calculate final price
        final_price = price - discount_amount
        return final_price
    else:
        # Return original price if discount is less than 20%
        return price


def main():
    """
    Main function to interact with user and calculate discount.
    """
    try:
        # Prompt user for original price
        price = float(input("Enter the original price of the item: Kshs "))
        
        # Prompt user for discount percentage
        discount_percent = float(input("Enter the discount percentage: "))
        
        # Calculate final price using the function
        final_price = calculate_discount(price, discount_percent)
        
        # Check if discount was applied and print appropriate message
        if discount_percent >= 20:
            print(f"Discount applied! Final price: Kshs {final_price:.2f}")
        else:
            print(f"No discount applied (discount less than 20%). Original price: Kshs {final_price:.2f}")

    except ValueError:
        print("Error: Please enter valid numeric values for price and discount percentage.")
    except Exception as e:
        print(f"An error occurred: {e}")


# Run the program
if __name__ == "__main__":
    main()

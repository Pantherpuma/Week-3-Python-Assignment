def calculate_discount(price, discount_percent):
    """
    Returns the final price after applying a discount if discount_percent >= 20.
    Otherwise, returns the original price unchanged.
    """
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    else:
        return price


if __name__ == "__main__":
    try:
        # Step 2: Prompt the user
        price_input = float(input("Enter the original price: "))
        discount_input = float(input("Enter the discount percentage: "))

        # Step 3: Simple validation
        if price_input < 0:
            print("Price cannot be negative.")
            raise SystemExit
        if discount_input < 0:
            print("Discount percentage cannot be negative.")
            raise SystemExit

        # Step 4: Use the function
        final_price = calculate_discount(price_input, discount_input)

        # Step 5: Print the result
        if discount_input >= 20:
            print(f"Final price after {discount_input:g}% discount: {final_price:.2f}")
        else:
            print(f"No discount applied (less than 20%). Price remains: {final_price:.2f}")

    except ValueError:
        print("Invalid input. Please enter numeric values for price and discount.")

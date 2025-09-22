# multiplication_table.py
# Day 11: For loops – multiplication table

def print_table(n, upto=10):
    """Print multiplication table for n from 1 to upto (inclusive)."""
    for i in range(1, upto + 1):
    
        print(f"{n:2} x {i:2} = {n * i:3}")

def main():
    
    try:
        num = int(input("Enter a number: ").strip())
    except ValueError:
        print("Invalid input. Please enter a whole number (e.g. 7).")
        return

    print(f"\nMultiplication table for {num} (1 to 10):\n")
    print_table(num, upto=10)

    choice = input("\nDo you want tables for numbers 1 to 5 as well? (y/n): ").strip().lower()
    if choice == "y":
        for n in range(1, 6):           
            print(f"\nTable for {n}:")
            print_table(n, upto=10)  

if __name__ == "__main__":
    main()

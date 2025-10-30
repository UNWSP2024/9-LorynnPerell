# Program #3: Average Numbers
# Assume a file containing a series of integers is named numbers.txt and exists on the computer's disk.
# (please use the provided numbers.txt)
# Write a program that reads all of the numbers stored in the file and calculates their total.  

# The program should handle the following exceptions: 

# It should handle any IOError exceptions that are raised.
# It should handle any ValueError exceptions that are raised when the items that are read from the file 
# are converted to a number.
def sum_numbers_from_file():
     try:
        total = 0
        count = 0

        with open('numbers.txt', 'r') as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue 
                try:
                    num = int(line)
                    total += num
                    count += 1
                except ValueError:
                    print(f"Skipping invalid value: '{line}'")

        print(f"Total of numbers: {total}")
        if count > 0:
            print(f"Average of numbers: {total / count:.2f}")
        else:
            print("No valid numbers found.")

    except FileNotFoundError:
        print("Error: 'numbers.txt' not found. Make sure it’s in the same folder as this program.")
    except IOError:
        print("Error: Problem reading the file.")

# You don't need to change anything below this line:
if __name__ == '__main__':
    sum_numbers_from_file()
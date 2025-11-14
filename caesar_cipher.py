import os

file1 = "Cipher1.txt"
file2 = "Cipher2.txt"
letters = "abcdefghijklmnopqrstuvwxyz"
directory_path = "./"
my_file1 = open(file1, "r")
my_file2 = open(file2, "r")
lines1 = my_file1.readlines()
lines2 = my_file2.readlines()
amount_to_be_shifted1 = lines1[0]
amount_to_be_shifted2 = lines2[0]
target_line1 = lines1[1]
target_line2 = lines2[1]

def print_original(file, lines):
    """Print out the original text file"""
    print(f"{file} original message:")
    for file in lines:
        print(file.strip(), end='')
    print("\n")

def decorative_stuff():
    """Just for decorations"""
    print("-" * 16)
    print()

def get_valid_input():
    """Gets the valid input from the user"""
    while True:
        try:
            file_choice = input("Choice: ")
            return file_choice
        except ValueError:
            print("Invalid.")

def decode_txt_file(target_line, letters, amount_to_be_shifted):
    """Decoded the two text files"""
    full_decoded_messsage = ""
    for line in target_line:
        if line == " ":
            full_decoded_messsage += " "
        elif line not in letters:
            full_decoded_messsage += line
        elif line in letters:
            shifted = int(letters.find(line)) - int(amount_to_be_shifted)
            full_decoded_messsage += letters[shifted]

    print("Decoded message:")
    print(full_decoded_messsage.upper())

def encode(letters):
    """Encodes message the user types"""
    full_encoded_messsage = ""
    encode_message = input("Enter a message to encode: ")

    while True:
        try:
            amount_to_be_shifted = int(input("Enter the amount you want to shift: "))
            break
        except ValueError:
            print("Invalid.\nMust be a number.\n")

    for line in encode_message:
        if line == " ":
            full_encoded_messsage += " "
        elif line in letters:
            shifted = (int(letters.find(line)) + int(amount_to_be_shifted)) % 26
            full_encoded_messsage += letters[shifted]
        else:
            full_encoded_messsage += line
        
    print("Encoded message:")
    print(full_encoded_messsage)
    print()

def print_out_files():
    """Prints out the file options for the user"""
    all_files = os.listdir(directory_path)
    files_only = [file for file in all_files if os.path.isfile(os.path.join(directory_path, file)) and file.endswith("txt")]
    print("Files that you can decode:", end=" ")
    for file in files_only:
        print(file, end=" ")
    print()

def print_options():
    """Print the options for the user"""
    print("*" * 29)
    print("Enter 1 to decode Cipher1.txt\nEnter 2 to decode Cipher2.txt\nEnter 3 to encode something\nEnter \'q\' to quit")
    print("*" * 29)

def main():
    """Everything put together"""
    print_out_files()
    print_options()

    while True:
        
        file_choice = get_valid_input()
        if file_choice == "1":
            print_original(file1, lines1)
            decode_txt_file(target_line1, letters, amount_to_be_shifted1)
            decorative_stuff()

        elif file_choice == "2":
            print_original(file2, lines2)
            decode_txt_file(target_line2, letters, amount_to_be_shifted2)
            decorative_stuff()

        elif file_choice == "3":
            encode(letters)

        elif file_choice == "q":
            print("Thank you for using my program.")
            break

        else:
            print("Invalid choice.")

        my_file1.close()

if __name__ == "__main__":
    main()
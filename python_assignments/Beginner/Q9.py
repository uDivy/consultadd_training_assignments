def count_frequency(input_list):
    frequency = {}
    for item in input_list:
        frequency[item] = frequency.get(item, 0) + 1
    return frequency

def main():
    user_input = input("Enter the elements of the list separated by space: ")
    input_list = []
    for item in user_input.split():
        try:
            input_list.append(int(item))
        except ValueError:
            input_list.append(item)
            
    print(f"Input_list = {input_list}")
    
    freq_count = count_frequency(input_list)
    print(f"Frequency count: {freq_count}")

if __name__ == "__main__":
    main()

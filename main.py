class ListProcessor:
    def __init__(self):
        pass

    def get_odd_numbers(self, limit):
        return [i for i in range(limit) if i % 2 != 0]

    def capitalize_fruits(self, fruits):
        return [fruit.capitalize() for fruit in fruits]

processor = ListProcessor()
num = int(input("Enter a number: "))
odd_list = processor.get_odd_numbers(num)
print("Odd numbers below", num, ":", odd_list)

fruit_input = input("Enter fruit names separated by commas: ")
fruit_list = [f.strip() for f in fruit_input.split(',')]
capitalized = processor.capitalize_fruits(fruit_list)
print("Capitalized fruits:", capitalized)
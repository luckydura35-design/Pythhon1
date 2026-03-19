def comparison(tip_included, total_amount):
    print(f"Tip Included: {tip_included}")
    print(f"Bill over 5000: {total_amount > 5000}")

def print_bill(customer_name, first_item_name, first_item_price, second_item_name, second_item_price, subtotal, tip, total, amount_per_person, tip_included):
    print("=============================================")
    print("              Cafe Bill")
    print("=============================================")
    print(f"Customer Name: {customer_name}")
    print(f"First Item: {first_item_name} - ${first_item_price:.2f}")
    print(f"Second Item: {second_item_name} - ${second_item_price:.2f}")
    print("---------------------------------------------")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tip (10%): ${tip:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Amount per Person: ${amount_per_person:.2f}")
    print("=============================================")
    comparison(tip_included, total)

customer_name = input("Enter the customer's name: ")
first_item_name = input("Enter the name of the first item: ")
first_item_price = float(input("Enter the price of the first item: "))
second_item_name = input("Enter the name of the second item: ")
second_item_price = float(input("Enter the price of the second item: "))
number_of_people = int(input("Enter the number of people sharing the bill: "))

subtotal = first_item_price + second_item_price
tip = subtotal * 0.1
total = subtotal + tip
amount_per_person = total / number_of_people
tip_included = True if subtotal == total else False
 
print_bill(customer_name, first_item_name, first_item_price, second_item_name, second_item_price, subtotal, tip, total, amount_per_person, tip_included)
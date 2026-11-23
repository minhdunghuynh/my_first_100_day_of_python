from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

machine_on = True
while machine_on:
    choice = input(f"What would you like? ({menu.get_items()}):")

    if choice == "off":
        machine_on = False

    elif choice == "report":
        coffee_maker.report()
        money_machine.report()

    else:
        drink = menu.find_drink(choice)

        if drink is None:
            continue

        if not coffee_maker.is_resource_sufficient(drink):
            continue

        if money_machine.make_payment(drink.cost) is False:
            continue

        coffee_maker.make_coffee(drink)













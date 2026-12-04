"""
Practice 3 (Functions) — Exercise 2: International Calling Card
You buy an international calling card to Germany. The calling card
company has some special offers:
  (a) Charge < $10:  no bonus.
  (b) Charge < $25:  +$3 extra phone time.
  (c) Charge < $50:  +$8 extra phone time.
  (d) Charge < $100: +$20 extra phone time.
  (e) Charge >= $100: +$25 extra phone time.

Write a function that takes the amount the user wants to charge and
returns the actual value charged (amount + bonus). In the script,
let the user enter a value to charge and print the actual value charged.
"""


def actual_charge(amount):
    switcher = {
        10: lambda x: x,
        25: lambda x: x + 3,
        50: lambda x: x + 8,
        100: lambda x: x + 20,
    }  
    for key in sorted(switcher.keys()):
        if amount < key:
            return switcher[key](amount)
    return amount + 25 

def main():
    amount = float(input("Enter value you want to charge >>> "))
    print(f"{actual_charge(amount):g} dollars were added to your calling card.")


if __name__ == "__main__":
    main()

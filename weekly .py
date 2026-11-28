print ("Service Order System")
name = input("Name ? ").strip()
area = input("Area ? ").strip()
raw_phone = input("Phone? ")
phone = raw_phone.replace(" ", "").replace("-", "").strip()
if phone == "":
    phone = "03206964239"
if not (phone.isdigit() and len(phone) == 11):
    print(
        "Note: Phone number 11 digits ka hona chahiye! Default number use kiya ja raha hai."
    )
    phone = "03206964239"
print("\n1. AC Service (Base: 1000, Additional Hours: 800/hr)")
print("2. Carpenter (Base: 1200, Additional Hours: 800/hr)")
print("3. Electrician (Base: 1500, Additional Hours: 900/hr)")

choice = int(input("\nService number chunein (1, 2, ya 3): "))
hours = int(input("Hours ? "))

if choice == 1:
    service_name = "AC Service"
    base_charge = 1000
    extra_rate = 800
elif choice == 2:
    service_name = "Carpenter"
    base_charge = 1200
    extra_rate = 800
elif choice == 3:
    service_name = "Electrician"
    base_charge = 1500
    extra_rate = 900
else:
    print("Galat choice! Default AC Service select ki ja rahi hai.")
    service_name = "AC Service"
    base_charge = 1000
    extra_rate = 800

if hours > 1:
    extra_hours = hours - 1
    total_bill = base_charge + (extra_hours * extra_rate)
elif hours == 1:
    total_bill = base_charge
else:
    total_bill = 0

if name == "":
    name = "Ramzan"

print("\n====================================")
print(f"Thankyou for Order {name}")
print(f"Our Representative will arrive to {area}")
print(f"your contact no is {phone}")
print(f"Your total Bill payable is : {total_bill:,}")
print("====================================")

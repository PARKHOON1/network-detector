# GitHub Repo Link:
# https://github.com/parkhoon1/network-detector

print("===================================")
print("📱 NETWORK PROVIDER DETECTOR")
print("===================================")

while True:

    number = input("\nEnter Phone Number: ")

    if number.startswith("+234"):
        number = "0" + number[4:]

    if len(number) != 11 or not number.isdigit():
        print("❌ Invalid phone number")
        continue

    prefix = number[:4]

    mtn = ["0803","0806","0703","0706","0813","0816","0810","0814","0903","0906"]
    airtel = ["0802","0808","0708","0812","0902","0907","0912"]
    glo = ["0805","0807","0705","0815","0811","0905"]
    nine_mobile = ["0809","0817","0818","0908","0909"]

    if prefix in mtn:
        print("✅ MTN Nigeria")

    elif prefix in airtel:
        print("✅ Airtel Nigeria")

    elif prefix in glo:
        print("✅ GLO Nigeria")

    elif prefix in nine_mobile:
        print("✅ 9Mobile Nigeria")

    else:
        print("❓ Unknown Network")

    again = input("\nCheck another number? yes/no: ")

    if again.lower() != "yes":
        print("Goodbye 👋")
        break

from datetime import datetime

print("=" * 50)
print("      Keyboard Input Logger (Educational Demo)")
print("=" * 50)
print("Type anything below.")
print("Type EXIT to stop.\n")

with open("key_log.txt", "a", encoding="utf-8") as file:

    file.write("\n")
    file.write("Session Started : " + str(datetime.now()) + "\n")

    while True:

        text = input("Enter Text : ")

        if text.upper() == "EXIT":
            file.write("Session Ended\n")
            break

        file.write(text + "\n")

print("\nData saved successfully in key_log.txt")

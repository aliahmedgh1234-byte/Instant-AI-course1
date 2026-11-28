customers = [ "Ahmed", "Sara","Omar","Mona","Ali","Nour","Youssef","Hana"           #step 1
             ,"Khaled","Mariam","Hassan","Laila"]
             
scores = [91, 45, 78, 66, 88, 30,
    72, 95, 51, 60, 84, 39]

risk_levels = []

for name, score in zip(customers, scores):          #step 2
    if score >= 85:
        risk_levels.append("High")
    elif score >= 60:
        risk_levels.append("Medium")
    else:
        risk_levels.append("Low")

high_count=0                   #step 3
medium_count=0
low_count=0
average_count=0

for level in risk_levels:
    if level == "High":
        high_count += 1
    elif level == "Medium":
        medium_count += 1
    elif level == "Low":
        low_count += 1

average_count += 1

best_name = customers[0]              #step 4
best_score = scores[0]
worst_name = customers[0]
worst_score = scores[0]

for name, score in zip(customers, scores):
    if score < best_score:
        best_score = score
        best_name = name
    elif score > worst_score:
        worst_score = score
        worst_name = name

print("========== CUSTOMER RISK REPORT ==========")       #step 5
print("Name       Score    Risk")
print("------------------------------------------")

for customer, score, level in zip(customers, scores, risk_levels):
    print(f"{customer}       {score}       {level}")

print("=============== SUMMARY ================")
print(f"High Risk:   {high_count}")
print(f"Medium Risk: {medium_count}")
print(f"Low Risk:    {low_count}")
print(f"Average Score: {average_count:.2f}")
print(f"Best Customer:  {best_name} ({best_score})")
print(f"Worst Customer: {worst_name} ({worst_score})")


while True:
    print("========== MENU ==========")               #step 6
    print("1. Show All Customers")
    print("2. Search for a Customer")
    print("0. Exit")
    print("==========================")
    choice = input("Enter your choice: ")

    if choice == "1":
        for customer, score, level in zip(customers, scores, risk_levels):
            print(customer, score, level)
        print("High Risk:", high_count)
        print("Medium Risk:", medium_count)
        print("Low Risk:", low_count)
        print("Average Score:", round(average_count, 2))
        print("Best Customer:", best_name, best_score)
        print("Worst Customer:", worst_name, worst_score)

    elif choice == "2":
        name = input("Enter customer name: ")
        if name in customers:
            i = customers.index(name)
            print(customers[i], scores[i], risk_levels[i])
        else:
            print("Customer not found!")

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")

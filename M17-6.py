
# Addition Rule of Probability

P_A = float(input("Enter probability of event A: "))
P_B = float(input("Enter probability of event B: "))
P_AB = float(input("Enter probability of A and B: "))

# Addition Rule
P_union = P_A + P_B - P_AB

print("Probability of A or B =", P_union)

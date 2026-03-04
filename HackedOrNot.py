
print("Hello Welcome to Hacker Mania")
print("--------------------------------")
print()

user = input("Enter the mistake you did (give your mobile to someone / enter credentials on unwanted website / share private info): ")

mobile = "give your mobile to someone"
phishing = "enter credentials on unwanted website"
social_eng = "share private info"

if user == mobile:
    print("Possibility of Call Forwarding Attack (OTP may go to attacker)")
elif user == phishing:
    print("Possibility of Phishing Attack")
elif user == social_eng:
    print("Possibility of Social Engineering Attack")
else:
    print("You are safe for now")

print("Thank You For Comming Here")
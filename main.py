# Email Spam Detection

spam_keywords = ["win", "free", "offer", "money", "prize"]

email = input("Enter email text: ").lower()

is_spam = False

for word in spam_keywords:
    if word in email:
        is_spam = True
        break

if is_spam:
    print("This email is SPAM")
else:
    print("This email is NOT spam")

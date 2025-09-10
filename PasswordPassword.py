'''
import re 
def check_passwords(passwords):
    valid_passwords=[]
    for pwd in passwords:
        if(6<=len(pwd)<=12
            and re.search("[a-z]",pwd)
            and re.search("[A-Z]",pwd)
            and re.search("[0-9]",pwd)
            and re.search("[$#@]",pwd)):
            valid_passwords.append(pwd)
    return valid_passwords
user_input=input("Enter comma-seperated passwords:")
password_list=[p.strip() for p in user_input.split(",")]
valid=check_passwords(password_list)
print(",".join(valid))
'''
def unique_sorted_words(text):
    words=text.split()
    unique_words=sorted(set(words))
    return " ".join(unique_words)
user_input=input("Enter words:")
result=unique_sorted_words(user_input)
print(result)
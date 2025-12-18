import math
import re 
COMMON_WORDS = "rockyou.txt"

def check_wordlist_stream(password, path) :
    pw = password.lower()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if line.strip() == pw:
                return True
    return False


def normalize(password):
    subs = {
        '0':'o','1':'i','3':'e','4':'a',
        '5':'s','7':'t','@':'a','$':'s','!':'i'
    }
    return "".join(subs.get(c.lower(), c.lower()) for c in password)


def weak_word_detected(password, path):
    norm = normalize(password)                        
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for word in f:
            w = word.strip().lower()                   
            if len(w) >= 4 and w in norm:
                return True
    return False


def guess_space(password):
    charset = 0
    if any(c.islower() for c in password): charset += 26
    if any(c.isupper() for c in password): charset += 26
    if any(c.isdigit() for c in password): charset += 10
    if any(not c.isalnum() for c in password): charset += 32
    return charset ** len(password)


def crack_time(password, guesses_per_second):
    space = guess_space(password)
    seconds =  space /(2*guesses_per_second)
    return seconds

def crack_judge(password, guesses):
    avg_time = guess_space(password) / (2 * guesses)

    min_safe_time = 60 * 60 * 24 * 365  

    if avg_time < min_safe_time:
        print("your pwd can be cracked quickly")
    else:
        print("your avg crack time is good")



def format_time(seconds):
    units = [
        ("years", 60*60*24*365),
        ("days", 60*60*24),
        ("hours", 60*60),
        ("minutes", 60),
        ("seconds", 1)
    ]

    result = []
    for name, value in units:
        if seconds >= value:
            qty = int(seconds // value)
            seconds %= value
            result.append(f"{qty} {name}")
    return ", ".join(result) or "less than a second"




def entropy(password):
    size = 0

    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"[0-9]", password):
        size += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        size += 32  

    if size == 0:
        return 0
    
    ent = len(password) * math.log2(size)
    return round(ent, 2)


def StrenghCheck(password): 

    score = 0
    k = entropy(password)

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2

    
    if k < 28:
        score += 1
    elif k < 36:
        score += 2
    elif k < 60:
        score += 3
    elif k < 80:
        score += 4
    else:
        score += 5

    
    if weak_word_detected(password, COMMON_WORDS)==True or check_wordlist_stream(password,COMMON_WORDS)==True:
        return "your password is out for the grabs you better change it"
   
          
    if score <= 6:
        return "your password is weak"
    elif score <= 10:
        return "it's alright but it should be better"
    else:
        return "even CIA can't come close to you (JK)"


def password_feedback(password,guesses):
    problems = []

    crack_judge(password,guesses)

    if len(password) < 8:
        problems.append("Password must be at least 8 characters long")

    if not re.search(r"[A-Z]", password):
        problems.append("Add at least one uppercase letter")

    if not re.search(r"[a-z]", password):
        problems.append("Add at least one lowercase letter")

    if not re.search(r"[0-9]", password):
        problems.append("Add at least one number")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        problems.append("Add at least one special character")

    if not problems:
        print("Strong password")
    else:
        print("needs some work like:\n" + "\n".join(problems))
    

pwd = input("enter your password: ")
guesses = int(input("how many guesses per second: "))   
time = crack_time(pwd, guesses)
t = format_time(time)


password_feedback(pwd,guesses)
check_wordlist_stream(pwd,COMMON_WORDS)
print("it would take " + t + " to crack")
print(StrenghCheck(pwd))


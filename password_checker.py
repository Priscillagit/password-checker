import re
import requests

# ---------------- Password Strength Checker ----------------
def check_strength(password: str) -> dict:
    """Check password strength based on rules."""
    strength = {
        "length": len(password) >= 8,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "digit": bool(re.search(r"\d", password)),
        "special": bool(re.search(r"[@$!%*?&]", password))
    }
    strength["overall"] = all(strength.values())
    return strength


# ---------------- Check if password was breached ----------------
def check_pwned(password: str) -> int:
    """Check if password has been leaked using HaveIBeenPwned API (k-anonymity)."""
    import hashlib

    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    response = requests.get(url)
    if response.status_code != 200:
        raise RuntimeError("Error fetching data from HIBP API")

    hashes = (line.split(":") for line in response.text.splitlines())
    for h, count in hashes:
        if h == suffix:
            return int(count)
    return 0


# ---------------- Main ----------------
if __name__ == "__main__":
    pwd = input("Enter a password to check: ")

    print("\nChecking strength...")
    results = check_strength(pwd)
    for rule, passed in results.items():
        print(f"{rule.capitalize():10}: {'✔️' if passed else '❌'}")
import requests
import hashlib
import sys
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def request_api_data(query_char):
    url = 'https://api.pwnedpasswords.com/range/' + query_char
    res = requests.get(url)
    if res.status_code != 200:
        raise RuntimeError(f'Error fetching: {res.status_code}, check the API and try again.')
    return res

def get_password_leaks_count(hashes, hash_to_check):
    hashes = (line.split(':') for line in hashes.text.splitlines())
    for h, count in hashes:
        if h == hash_to_check:
            return count
    return 0

def pwned_api_check(password):
    sha1password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    first5_char, tail = sha1password[:5], sha1password[5:]
    response = request_api_data(first5_char)
    return get_password_leaks_count(response, tail)

def main(args):
    for password in args:
        count = pwned_api_check(password)
        if count:
            print(Fore.RED + f'❌ "{password}" was found {count} times! Change your password.')
        else:
            print(Fore.GREEN + f'✅ "{password}" was NOT found. This password looks safe!')
    return 'Done!'

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

    if results["overall"]:
        print("\n✅ Strong password!")
    else:
        print("\n⚠️ Weak password, improve it!")

    print("\nChecking breaches (HaveIBeenPwned)...")
    try:
        breaches = check_pwned(pwd)
        if breaches:
            print(f"⚠️ This password has been seen {breaches} times in breaches!")
        else:
            print("✅ This password has not been found in known breaches.")
    except Exception as e:
        print(f"Could not check breaches: {e}")

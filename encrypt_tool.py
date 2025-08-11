import marshal, getpass, base64, os


import os
import time

# Clear screen
os.system("clear")

# Logo & Header
print("""\033[1;32m
  ____  ___    ____  ______  __
 / __ \/   |  / __ )/ __ ) \/ /
/ /_/ / /| | / __  / __  |\  / 
/ _, _/ ___ |/ /_/ / /_/ / / /  
/_/ |_/_/  |_/_____/_____/ /_/   

\033[0m\033[1;36m""" + "-"*48)

# Profile Info
print("\033[0m\033[1;33m👑 Owner   : \033[1;37mRabby")
print("\033[0m\033[1;33m💻 Github  : \033[1;37mRabby-152")
print("\033[0m\033[1;33m📘 Facebook: \033[1;37mMd Rabby")
print("\033[0m\033[1;36m" + "-"*48)

# Facebook follow prompt
print("\033[0m\033[1;35m📢 FOLLOW MY TELEGRAM:")
time.sleep(2)

# Horizontal line
print("\033[0m\033[1;36m" + "-"*48)

# Wait for user input
input("\033[1;33m[•] PRESS ENTER TO CONTINUE...\033[0m")

# Open Facebook profile
os.system("termux-open-url https://t.me/RABBY_VAI152")
# Terminal Colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

print(f"{BLUE}🔒 Python Script Encryption Tool {RESET}")
# Input Script Name
input_file = input(f"{YELLOW}📂 Enter script filename : {RESET}")

if not os.path.exists(input_file):
    print(f"{RED}❌ File not found!{RESET}")
    exit()

# Password Input
password = getpass.getpass(f"{GREEN}🔑 Set password: {RESET}")

# Read target script
with open(input_file, "r", encoding="utf-8") as f:
    code_data = f.read()

# Marshal compile & encrypt
compiled_code = compile(code_data, "<encrypted>", "exec")
encrypted_data = marshal.dumps(compiled_code)

# Base64 encode
final_data = base64.b64encode(encrypted_data).decode("utf-8")

# Output file
output_file = "encrypted_script.py"
with open(output_file, "w", encoding="utf-8") as f:
    f.write(f"""
import marshal, base64, getpass
pwd = getpass.getpass("🔑 Enter password: ")
if pwd != {repr(password)}:
    print("❌ Wrong password!")
    exit()
data = base64.b64decode({repr(final_data)})
exec(marshal.loads(data))
""")

print(f"{GREEN}✅ Encrypted file saved as: {output_file}{RESET}")
print(f"{BLUE}💡 Share only the encrypted file, password required to run!{RESET}")

1.
name = "rahUl daHaL"
print( name.title())
2.
password = "Pass@123"
print(password.lower())
3.
movie = "spider-man no way home"
print(movie.title())
4.
heading = "annual sports day"
print(heading.upper())
5.
text = "hELLO wORLD"
print(text.swapcase())
6.
word = "System error detected, error code 404"
print(word.find("error"))
7.
email = input("Enter your email:")
print(email.endswith("@gmail.com"))
8.
word = "Get free stuff, free gifts and free coupons now!"
Print( word.count("free"))
9.
website = input ("enter url:")
print(website.startswith("https"))
10.
keyword = "python is a programming language"
print("python" in keyword)
11.
message = "Transaction FAILED due to low balance"
print(message.index("FAILED"))
12.
file_name = "budget_report.pdf"
print(file_name.endswith(".pdf"))
13.
number = "+977-9841123111"
print(number.starswith("+977"))
14.
url = "https://www.moha.gov.np/"
print(url.endswith(".gov.np/"))
15.
text = " Great service! "
print(text.strip())
16.
message = "I hate this, hate it completely"
print(message.replace("hate", "****"))
17.
filename = "///student_records.pdf"
print(filename.lstrip('/'))
18.
price = "Price: $120.33 "
print(price.rstrip(' ')and phone.replace('Price: $', ' '))
19.
phone +"+977 984-123-4567"
print(phone.replace("-","") and phone.replace(" "," "))
20.
data = "Aarav,22,Kathmandu,Computer Science"
parts = data.split(',')
for p in parts: print(p)
21.
words = "Python, Coding, Nepal, Tech"
word_list = words.split(",")
result = " ".join("#"+ word for word in word_list)
print(result)
22.
name = "Ram, Shyam, Hari, Sita"
count = len(name.split(","))
print(count)
23.
words = ['The', 'flight', 'departs', 'at','6AM']
sentences =" ".join(words)
print(sentences)
24.
age = input("enter age:")
print(age.isdigit())
25.
username = input("enter username:")
print(username.isalnum)
26.
stds_name = input("enter the name of students:")
print(stds_name.isalpha)
27.
pin_num = input("enter your pin:")
print(pin_num.isupper())
28.
text = input("enter something:")
print(text.isspace())
#The spam detector(search in stream)-linear search
spam=["marvel","bat","iron","spam","123"]
msg=input("Search spam:")

for i in spam:
    if i==msg:
        print("Spam Found:",msg)
        break;
else:
    print("Not found:")
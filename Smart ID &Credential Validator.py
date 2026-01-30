sid=input("Enter Student ID:")
email=input("Enter Email ID:")
password=input("Enter Password:")
ref=input("Enter Referral code:")

if len(sid)==7 and sid[0]=='C' and sid[1]=='S' and sid[2]=='E' and sid[3]=='-' and sid[4]>='0' and sid[4]<='9' and sid[5]>='0' and sid[5]<='9' and sid[6]>='0' and sid[6]<='9':
    if email.find('@')>0 and email.find('.')>email.find('@') and email[-4]=='.' and email[-3]=='e' and email[-2]=='d' and email[-1]=='u':
        if len(password)>=8 and password[0]>='A' and password[0]<='Z' and (password.find('0')!=-1 or password.find('1')!=-1 or password.find('2')!=-1 or password.find('3')!=-1 or password.find('4')!=-1 or password.find('5')!=-1 or password.find('6')!=-1 or password.find('7')!=-1 or password.find('8')!=-1 or password.find('9')!=-1):
            if len(ref)==6 and ref[0]=='R' and ref[1]=='E' and ref[2]=='F' and ref[3]>='0' and ref[3]<='9' and ref[4]>='0' and ref[4]<='9' and ref[5]=='@':
                print("APPROVED")
            else:
                print("REJECTED")
        else:
            print("REJECTED")
    else:
        print("REJECTED")
else:
    print("REJECTED")


import mysql.connector as con
mydb=con.connect(host='localhost',user='root',passwd='1234')
mycursor=mydb.cursor()

print('''
----------------------------------------------------
    WELCOMING YOU TO OUR SHOPPING CART!
----------------------------------------------------

''')

#Creating database and tables.

mycursor.execute('create database if not exists cartwheels')
mycursor.execute('use cartwheels')
mycursor.execute('create table if not exists login(username varchar(25) not null,password varchar(8) not null)')
mycursor.execute('create table if not exists purchase(ord_date date not null,name varchar(25) not null,pcode int not null,amount int not null)')
mycursor.execute('create table if not exists stock(pcode int not null,pname varchar(25) not null,quantity int not null,price int not null)')
mydb.commit()

#Creating Admin password
k=0
mycursor.execute('select * from login')
for i in mycursor:
    k+=1
if (k==0):
    mycursor.execute("insert into login values ('username','cs12')")#password for admin
    mydb.commit()


while True:
    print('''
        1. Admin
        2. Customer
        3. Exit
    ''')

    ch=int(input('Enter your choice: '))
    if (ch==1):
        passs=input('Enter password: ')
        mycursor.execute('select * from login')
        for i in mycursor:
            username,password=i
        if (passs==password):
            print('WELCOME')

            loop2='y'
            while(loop2=='y' or loop2=='Y'):
                print('''
                    1. Add new item
                    2. Updating price
                    3. Deleting item
                    4. Display item
                    5. Change password
                    6. log out            
                ''')
                ch=int(input('Enter your choice: '))
                if(ch==1): #adding new item
                    loop='y'
                    while(loop=='y' or loop=='Y'):
                        pcode=int(input('enter product code: '))
                        pname=input('Enter product name: ')
                        quantity=int(input('enter product quantity: '))
                        price=int(input('enter product price: '))
                        mycursor.execute("insert into stock(pcode,pname,quantity,price) values('"+str(pcode)+"','"+pname+"','"+str(quantity)+"','"+str(price)+"')")
                        mydb.commit()
                        print('record inserted!')
                        loop=input('do you want to enter more items? y/n: ')
                    loop2=input('Do you want to continue edit stock? y/n: ')
                elif(ch==2):
                    loop='y'
                    while (loop2=='y' or loop2=='Y'):


                        pcode=int(input('enter product code: '))
                        new_price=int(input('enter new price: '))
                        mycursor.execute("update stock set price='"+str(new_price)+"' where pcode='"+str(pcode)+"'")
                        mydb.commit()
                        loop=input('Do you want to change price of any other item(y/n): ')
                    loop=input('Do you want to continue editing stock|(y/n): ')
                elif(ch==3):
                    loop='y'
                    while(loop=='y' or loop=='Y'):
                        pcode=int(input('Enter product code: '))
                        mycursor.execute("delete from stock where pcode='"+str(pcode)+"'")
                        mydb.commit()
                        loop=input('Do you want to enter more (y/n): ')
                    loop2=input('Do you want to continue editing (y/n): ')
                elif(ch==4):
                    mycursor.execute('select * from stock')
                    print('pcode || pname || quantity || price')
                    for i in mycursor:
                        t_code,t_name,t_quan,t_price= i
                        print(f"{t_code} ||{t_name} || {t_quan} || {t_price}")
                elif(ch==5):
                    old_passs=input('enter old password : ')
                    mycursor.execute('select * from login')
                    for i in mycursor:
                        username,password=i
                    if (old_passs==password):
                        new_passs=input('Enter new password: ')
                        mycursor.execute("update login set password='"+new_passs+"'")
                        mydb.commit()
                elif(ch==6):
                    break
                
                
                    





        else:
            print('Wrong Password')
            print('ACCESS DENIED!')
    elif(ch==2):
        print('''
                    1. Item Bucket
                    2.Payment
                    3. View Available Item
                    4. Go Back
                              
                ''')
        ch2=int(input('Enter your choice: '))
        if (ch2==1):
            name=input('Enter your name: ')
            pcode=int(input('Enter product code : '))
            quantity=int(input('Enter product quantity: '))
            mycursor.execute("select * from stock where pcode='"+str(pcode)+"'")
            
            for i in mycursor:
                t_code,t_name,t_quan,t_price= i
            amount=t_price*quantity
            net_quan=t_quan-quantity
            
            mycursor.execute("update stock set quantity='"+str(net_quan)+"' where pcode='"+str(pcode)+"'")
            mycursor.execute("insert into purchase values(now(),'"+name+"','"+str(pcode)+"','"+str(amount)+"')")
        elif(ch2==2):
            print(f"amount to be paid {amount}")
        elif(ch2==3):
            print("CODE || NAME || PRICE")  
            mycursor.execute('select * from stock')
            for i in mycursor:
                t_code,t_name,t_quan,t_price= i
                print(f"{t_code} || {t_name} || {t_price}")
        elif(ch2==4):
            break
    elif(ch==3):
        break
    

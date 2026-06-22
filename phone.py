numberlist=[]
def showmenu():
    print(""" 
1.add
2.update
3.delete
4.exit or quit
5.view
    """)
    def askUser():
        choice=input("enter choice:")
        return choice
    def add():
        uername=input("enter name")
        usernumber=input("enter number")
        contact={
           "name":username,
           "number":usernumber
           }
        numberlist.append(contact)
        print("contact save")
    def view():
        print(numberlist)    
    while true:
        showmenu()
        choice=askuser()
        match(choice):
            case'1':
              add()
            case'2':
              pass
            case'3':
              pass
            case'4':
              break
            case'5':
              view()
            case'6':
                print(numberlist)

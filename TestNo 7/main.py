import Q1
while True:
    print("\n....Book Management....")
    print("1.Add Book")
    print("2.Delete Book")
    print("3.Display Book")
    print("4.Search Book")
    print("5.Exit")

    c=int(input("Enter your choice"))
    if c==1:
        Q1.add_b()
    elif c==2:
        Q1.delete_b()
    elif c==3:
        Q1.display_b()
    elif c==4:
        Q1.search_b()
    elif c==5:
        print("Thank You...!!")
        break
    else:
        print("Invalid choice")
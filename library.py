from library_module import *

try:
    n = looping()

    while n != 9 :
            
            if n == 1:
                display_all()

            elif n == 2 :
                search() 

            elif n == 3:
                borrow()

            elif n == 4:
                returnbook()

            elif n == 5:
                addbooks()

            elif n == 6:
                match()
                
            elif n == 7:
                display_genre()

            elif n == 8:
                search_by_genre()

            else:
                print("\nInvalid input. Please enter choice in between 1 to 9 only.\n")

            n = looping()
        
    else:
        print("Thanks for using!!!")

except ValueError:
    
    print("Please enter valid values.")
    n = looping()

except Exception as e:

    print(f"\nERROR:{e}") 
    n = looping()

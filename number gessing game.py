
import random
print("***************************************************")
print("*    Hi Wellcome to our number gessing game !     *")
print("*    ----------------------------------------     *")
print("*     this game is realy fun and chalenging , it  *\n"
      "*  consist of four levels of defeculty (eazy ,    *\n"  
      "*  medium ,  hadr and super hard ) , wechose a    *\n"
      "*  number and you guess it , and deprnding on     *\n"
      "*  your gess you give you tou outputs ether too   *\n"
      "*  hight or too low untill you gess it ald you    *\n"
      "*  can pass into the next level                   *\n"
      "*  ---------------------------------------------  *\n"
      "*        so do you want to start                  *\n"
      "*     1:Yes                    2 : No             *\n")
print("***************************************************")
while True :
    chose_start = str(input(("Enter your choice ! :   ")))
    if chose_start == '2':
        print(" thanks for visiting ! , good by \n")
        exit()
    elif chose_start =='1':
        break
    else :
        print("Wrong choice. Please enter 1 or 2:    \n ")
 
 
loop = 1
print(" You are now on level ",loop,":\n"
      " -------------------------")
while loop <=4 :     
    num = random.randint(1,10**loop)

    while True :
        print("chouse a number from 1 to " ,10**loop ,":")
        chosen_num = int(input(" what is you guess ? \n"))
        if chosen_num > 10**loop :
            print("sorry you number should be within the range of 1 to ",10**loop,"\n")
        elif (chosen_num <=10**loop ) and (chosen_num > num):
            print("sorry too big , try again !\n")
        elif (chosen_num == num):
            print("great work you gesed it !!!\n")
            break 
        elif (chosen_num < num ) and ( chosen_num >=1):
            print ("sorry too small , try again !\n")
        else :
            print("wring input you should pick a number from 1 to" , 10**loop , "\n")
    loop += 1
    if loop < 5 :
        print("*********************\n"
          "*  YOU WON !!!!!!!  *\n"
          "*  ---------------  *\n"
          "*********************\n"
          "Do you want to continue ?\n"
          "     1 : continiu    2: exit()     \n")
        while True :
            chose_exit = str(input("Enter your choice !\n"))
            if chose_exit =="1" :
                print(" You are now on level ",loop,":\n"
                  " ------------------------------")
                break 
            elif  chose_exit =="2" :
                print(" thanks for visiting ! , good by \n")
                exit()
            else :
                print("Wrong choice. Please enter 1 or 2:    \n ")

loop -=1
if loop  == 4 :
    print("**********************************************\n"
          "*  congratulation you completed the game !!  *\n"
          "*  ----------------------------------------  *\n"
          "**********************************************\n")
elif loop  > 1:
    print("*****************************************************************\n"
          "*  congratulation you completed ",loop," levels of the game !!  *\n"
          "*  -----------------------------------------------------------  *\n"
          "*****************************************************************\n")
else :
    print("****************************************************************\n"
          "*  congratulation you completed level ",loop," of the game !!  *\n"
          "*  ----------------------------------------------------------- *\n"
          "****************************************************************\n")
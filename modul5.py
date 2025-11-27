# '''
# modul5.py: 

# __author__  = "Eric Botander"
# __version__ = "1.0.0"
# __email__   = "eric.botander@elev.ga.dbgy.se"
# '''

while True:

    import random
    import os
    os.system ('cls')

    program1 = False
    program2 = False
    program3 = False
    program4 = False

    program = input("""
                    
        Vilket program vill du använda?
        
        Program 1, Skriv in ett tal programmet
        Program 2, Högre eller Lägre spel
        Program 3, Skriv ut 10 första teckena av ett ord eller mening programmet
        Program 4, Kapar mening efter 15 tecken programmet
                    
        Skriv in q för att avsluta.
        
        Skriv in 1, 2, 3 eller 4 för att använda respektive program:""")

    if program == "1":
        program1 = True

    elif program == "2":
        program2 = True

    elif program == "3":
        program3 = True

    elif program == "4":
        program4 = True

    elif program == "q":
        print("Avslutar...")
        break

    else:
        print("Du valde inget program!")
        input("Tryck enter för att välja igen")

    #Program 1, Skriv i, HögstaLägsta spel 1-13



    while program1 == True:

        os.system ('cls')

        number1 = str(input("""
                           
        Skriv in q för att återvända till huvudmenyn.
                        
        Skriv in ett tal: """))

        x1 = number1.isdigit()
        y1 = len(number1)

        if number1 == "q":
            os.system ('cls')
            break
        elif x1 == True:
            print(f""" 
        Bra jobbat! Du skrev in: {number1} och det innehåller {y1} tecken totalt!""")
        else:
            print("""
        Du får bara skriva siffor!""")

        input("""
        Tryck enter för att spela igen""")



    # Program 2, Högsta Lägsta spel 1-13   

    while program2 == True:

        os.system('cls')

        number2 = random.randint(1, 13) 
        nextnumber2 = random.randint(1, 13)
        
        guess = input(f"""

        Skriv in q för att återvända till huvudmenyn.
                      
        Högre eller Lägre spelet
                      
        Nuvarande nummer är {number2} är nästa nummer högre eller lägre?
        
        Svar (H/L/Q): """)

        if guess == "Q" or guess == "q":
            break
        elif guess == "H" or guess == "h":
            if number2 < nextnumber2:
                print(f"""
        Du hade rätt! Nya nummret var {nextnumber2}.""")
            else:
                print(f"""
        Du hade tyvärr fel! Nya nummret var {nextnumber2}.""")
        
        elif guess == "L" or guess == "l":
            if number2 > nextnumber2:
                print(f"""
        Du hade rätt! Nya nummret var {nextnumber2}.""")
            else:
                print(f"""
        Du hade tyvärr fel! Nya nummret var {nextnumber2}.""")
                
        else:
            print("""
        Skriv endast in H eller L!""")

        input("""
        Tryck enter för att spela igen!""")
        continue

    # Program 3 Skriv ut 10 första teckena av ett ord eller mening programmet

    while program3 == True:
        
        os.system('cls')

        word3 = str(input("""

        Skriv in q för att återvända till huvudmenyn.
                          
        Skriv ut 10 första teckena av ett ord eller mening programmet.
        
        Skriv in en mening eller ett ord: """))

        if word3 == "q" or word3 == "Q":
            break
        else:
            print(f"""
        
        {word3[:10]}...""")

        input("""
        
        Tryck enter för att använda programmet igen. """)

        #Program 4, Kapar ord om det är för långt

    while program4 == True:

        os.system('cls')

        word4 = str(input("""

        Skriv in q för att återvända till huvudmenyn.
                          
        Kapar din mening efter 15 tecken.
        
        Skriv in en mening: """))

        if word4 == "q" or word4 == "Q":
            break
        else: 
            print(f""" 

        {word4[:15]}...""")
            
        input("""
        
        Tryck enter för att använda programmet igen. """)
            


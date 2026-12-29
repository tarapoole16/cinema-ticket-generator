"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Author:Tara Poole
Module: Software Development Fundamentals SDEVH1001
CA1 Single Cinema Ticket Booking Application
Description: The aim of this program is to gather information from the user and output a neatly formatted receipt.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""
#Follow the IPO Model (Inputs, Processes, Outputs)

# Step 1: INPUTS:

#Prompt user to enter the film name, their age, the screen type and their viewing time and convert the age to an integer
film_name=input("Please enter the name of the film you would like to see today: ")
user_age=int(input("Please enter your age: "))
screen_type=input("Please enter the screen type (Standard, 3D, IMAX, VIP): ")
viewing_time=input("Please enter the time of viewing Morning (before 12:00am), Afternoon (12:00-17:59), Evening 18:00-00:00): ")

#Step 2: PROCESSES:

#Determine the base ticket price

if user_age >= 60:
    base_price = 7.50
elif user_age < 12:
    base_price = 6.50
else:
    base_price = 12.00

#Determine the age group based on the user's age

if user_age < 12:
    age_group = "Child"
elif user_age < 60:
    age_group = "Adult"
else:
    age_group = "OAP"

#Calculate the viewing time surcharge

if viewing_time.lower() == "morning":
    time_surcharge = 0.00
elif viewing_time.lower() == "afternoon":
    time_surcharge = 1.50
else:  
    time_surcharge = 3.00

total_price = base_price + time_surcharge

#Format prices and surcharges to 2 decimal places

base_price = f"€{base_price:.2f}"
time_surcharge = f"€{time_surcharge:.2f}"
total_price = f"€{total_price:.2f}"


#Step 3: OUTPUTS:

#Create header for the ticket receipt
print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")
message_1= "Omniplex Mahon Point Presents the " + viewing_time.title() + " Viewing of " + film_name.title()
print(f"|{message_1:^82}|")
print("|----------------------------------------------------------------------------------|")
message_2 = "Please keep this receipt for your records. Thank you for choosing Omniplex."
print(f"|{message_2:^82}|")
print("|----------------------------------------------------------------------------------|")


#Print the ticket receipt details in three columns with appropriate formatting

print(f"|{'Movie Name:':<37}|{film_name.title():^25}|{'€0.00':>17} |")
print(f"|{'Base Price:':<37}|{age_group:^25}|{base_price:>17} |")
print(f"|{'Time Surcharge:':<37}|{viewing_time.title():^25}|{time_surcharge:>17} |")
print(f"|{'Screen Type:':<37}|{screen_type.title():^25}|{'€0.00':>17} |")
print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")
print(f"|{'Total Price:':<63}|{total_price:>17} |")
print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")

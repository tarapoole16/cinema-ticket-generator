"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Author:Tara Poole
Module: Software Development Fundamentals SDEVH1001
CA2 Multiple Cinema Ticket Booking Application
Description: The aim of this program is to keep prompting the user purchase as many tickets as needed. The program should use a while loop to allow the user to book multiple tickets and output a receipt for each ticket booked.

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""
#Follow the IPO Model (Inputs, Processes, Outputs)

# Step 1: INPUTS:

#Define the valid movies in a list
valid_movies = ["Shrek 2", "Legally Blonde", "Clueless", "Double Jeopardy", "Gone Girl", "Verity"]

# Create empty lists to store the details of each ticket booked
film_names = []
user_ages = []
age_groups = []
screen_types = []
viewing_times = []
time_surcharges = []
ticket_total_prices = []
base_prices = []

#Create a variable to control the while loop for multiple ticket bookings. The loop will continue until the user indicates they do not want to buy another ticket.
buy_another_ticket = "yes"

while buy_another_ticket.lower() == "yes":
    #Ensure user enters a valid movie name from the list of valid movies.
    #If the user enters an invalid movie name, prompt them to enter a valid movie name until they do so.
    film_name=input("Please enter the name of the film you would like to see today: ")
    while film_name.title() not in valid_movies:
        print(f"Sorry, {film_name} is not showing at the moment. Please enter a valid movie name from the following list: Shrek 2, Legally Blonde, Clueless, Double Jeopardy, Gone Girl, Verity")
        film_name=input("Please enter the name of the film you would like to see today: ")
        # Gather remaining inputs from the user for age, screen type, and viewing time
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

    #Store the details of the ticket booked in the respective lists for later use
    film_names.append(film_name.title())
    user_ages.append(user_age)
    age_groups.append(age_group)
    screen_types.append(screen_type.title())
    viewing_times.append(viewing_time.title())
    time_surcharges.append(time_surcharge)
    ticket_total_prices.append(total_price)
    base_prices.append(base_price)

    #Ask the user if they would like to buy another ticket. If they enter "yes", the loop will continue and they will be prompted to enter the details for another ticket. If they enter "no", the loop will end and the program will output the receipt for all tickets booked.
    buy_another_ticket = input("Would you like to buy another ticket? (yes/no): ")


#Step 3: OUTPUTS: Will print once the user has finished booking tickets. The program will output a receipt for each ticket booked, with the details of the ticket and the total price.

#Create header for the ticket receipt
print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")
message_1= "Omniplex Mahon Point Multiple Ticket Booking Receipt"
print(f"|{message_1:^82}|")
print("|----------------------------------------------------------------------------------|")
message_2 = "Please keep this receipt for your records. Thank you for choosing Omniplex."
print(f"|{message_2:^82}|")
print("|----------------------------------------------------------------------------------|")

#Print a receipt section for each ticket booked, with the details of the ticket and the total price. The program will loop through the lists of ticket details and print each ticket's details in a formatted manner.
for i in range(len(film_names)):
    print(f"|{'Movie Name:':<37}|{film_names[i]:^25}|{'€0.00':>17} |")
    print(f"|{'Base Price:':<37}|{age_groups[i]:^25}|{base_prices[i]:>17} |")
    print(f"|{'Time Surcharge:':<37}|{viewing_times[i]:^25}|{time_surcharges[i]:>17} |")
    print(f"|{'Screen Type:':<37}|{screen_types[i]:^25}|{'€0.00':>17} |")
    print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")
    print(f"|{'Total Price:':<63}|{ticket_total_prices[i]:>17} |")
    print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")

#Calculate and print the total cost of all tickets booked by summing the total prices of each ticket. The program will convert the total price strings back to floats for calculation, and then format the final total price to 2 decimal places for display.
total_cost = sum(float(price[1:]) for price in ticket_total_prices)
print(f"|{'Grand Total:':<63}|{f'€{total_cost:.2f}':>17} |")
print("|~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~|")

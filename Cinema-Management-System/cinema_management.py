movies = {}
screenings = {}
reservations = {}
customers = {}
def add_movie(name, genre, duration, age_rating):
    movie_id = len(movies) + 1
    if type(duration) is not int or duration <= 0:
        return "Movie duration must be greater than zero."
    if type(name) is not str or name == "":
        return "Name slot can't be empty."
    if type(genre) is not str or genre == "":
        return "Genre slot can't be empty."
    if type(age_rating) is not int or age_rating < 0:
        return "Age rating slot can't be empty."
    movies[movie_id] = {
        "name":name,
        "genre":genre,
        "duration":duration,
        "age_rating":age_rating
    }
    return movie_id

def register_customer(name, phone):
    customer_id = len(customers) + 1
    if type(name) is not str or name == "":
        return "Name slot can't be empty."
    if type(phone) is not str or len(phone) != 11:
        return "Phone number slot can't be empty."
    customer = {
        "name":name,
        "phone":phone
    }
    customers[customer_id] = customer
    return customer_id

def find_customer(customer_id):
    if type(customer_id) is not int:
        return "Invalid id."
    if customer_id in customers:
        return customers[customer_id]
    return "Customer not found!"

def add_screening(movie_id, date, time, ticket_price, capacity):
    if type(movie_id) is not int:
        return "Invalid movie id."
    if movie_id in movies:
        if type(date) is not str or date == "":
            return "Date can't be empty."
        if type(ticket_price) is not int or ticket_price <= 0:
            return "Ticket price must be greater than zero."
        if type(capacity) is not int or capacity <= 0:
            return "Capacity must be greater than zero."
        if type(time) is not str or time == "":
            return "Time slot can't be empty."
        screening_id = len(screenings) + 1
        screening = {
            "movie_id":movie_id,
            "date":date,
            "time":time,
            "ticket_price":ticket_price,
            "capacity":capacity,
            "available_seats":capacity
        }
        screenings[screening_id] = screening
        return screening_id
    else:
        return "Movie ID does not exist."

def show_screening():
    if len(screenings) == 0:
        return "Screening not submitted."
    else:
        for screening_id in screenings:
            print("Screening", screening_id, ": ")
            if screenings[screening_id]["movie_id"] in movies:
                print(movies[screenings[screening_id]["movie_id"]]["name"])
            print("Date :", screenings[screening_id]["date"])
            print("Time :", screenings[screening_id]["time"])
            print("Capacity :", screenings[screening_id]["capacity"])
            print("Available seats :", screenings[screening_id]["available_seats"])
            print("Ticket price :", screenings[screening_id]["ticket_price"])
        return "Screenings showed successfully!"

def add_reservation(screening_id, customer_id, ticket_count):
    if screening_id not in screenings:
        return "Screening ID does not exist."
    if customer_id not in customers:
        return "Customer ID does not exist."
    if type(ticket_count) is not int or ticket_count <= 0:
        return "Ticket count must be greater than zero."
    if screenings[screening_id]["available_seats"] < ticket_count:
        return "Ticket count must be equal to available seats or less than that."
    reservation_id = len(reservations) + 1
    reservations[reservation_id] = {
        "screening_id":screening_id,
        "customer_id":customer_id,
        "ticket_count":ticket_count,
        "total_price":ticket_count * screenings[screening_id]["ticket_price"],
        "status":"active"
    }
    screenings[screening_id]["available_seats"] = screenings[screening_id]["available_seats"] - ticket_count
    return reservation_id

def cancel_reservation(reservation_id):
    if type(reservation_id) is not int or reservation_id <= 0:
        return "Reservation ID must be greater than zero."
    if reservation_id not in reservations:
        return "Reservation not found!"
    if reservations[reservation_id]["status"] not in ["cancelled", "active"]:
        return "Invalid status."
    if reservations[reservation_id]["status"] == "cancelled":
        return "Reservation has been cancelled."
    if reservations[reservation_id]["status"] == "active":
        reservations[reservation_id]["status"] = "cancelled"
    screenings[reservations[reservation_id]["screening_id"]]["available_seats"] = screenings[reservations[reservation_id]["screening_id"]]["available_seats"] + reservations[reservation_id]["ticket_count"]
    return "Reservation cancelled successfully!"

def get_customer_reservation(customer_id):
    if type(customer_id)  is not int or customer_id <= 0:
        return "Customer ID must be greater than zero."
    if customer_id not in customers:
        return "Customer ID not found!"
    else:
        found = False
        if len(reservations) <= 0:
            return "Any reservation submitted."
        for reservation_id in reservations:
            if reservations[reservation_id]["customer_id"] == customer_id:
                print("Reservation ID :", reservation_id)
                print("Movie name :", movies[screenings[reservations[reservation_id]["screening_id"]]["movie_id"]]["name"])
                print("Date :", screenings[reservations[reservation_id]["screening_id"]]["date"])
                print("Time :", screenings[reservations[reservation_id]["screening_id"]]["time"])
                print("Ticket count :", reservations[reservation_id]["ticket_count"])
                print("Total price :", reservations[reservation_id]["total_price"])
                print("Reservation status :", reservations[reservation_id]["status"])
                found = True
        if found != True:
            return "Customer hasn't any reservations."    
    return "Reservations informations showed successfully!"

def search_movie(keyword):
    if type(keyword) is not str or keyword == "":
        return "Invalid keyword!"
    found = False
    for movie_id in movies:
        if keyword.lower() in movies[movie_id]["name"].lower():
            print("Name :", movies[movie_id]["name"])
            print("Genre :", movies[movie_id]["genre"])
            print("Duration :", movies[movie_id]["duration"])
            print("Age rating :", movies[movie_id]["age_rating"])
            found = True
    if found != True:
        return "Movie not found!"
    else:
         return "Movie searched successfully!"

def generate_report(report_type):
    if type(report_type) is not str or report_type not in ["sales", "screenings", "movies"]:
        return "Report type must be one of the ((sales, screenings, movies))"
    if report_type == "sales":
        if len(reservations) == 0:
            return "Any reservations submitted!"
        active_reservations = 0
        cancelled_reservation = 0
        total_revenue = 0
        total_sold_tickets = 0
        for reservation_id in reservations:
            if reservations[reservation_id]["status"] == "active":
                active_reservations += 1
                total_revenue += reservations[reservation_id]["total_price"]
                total_sold_tickets += reservations[reservation_id]["ticket_count"]
            if reservations[reservation_id]["status"] == "cancelled":
                cancelled_reservation += 1
        return f"Reservation count : {len(reservations)}\nActive reservations : {active_reservations}\nCancelled reservations : {cancelled_reservation}\nTotal revenue : {total_revenue}\nTotal sold tickets : {total_sold_tickets}"
    if report_type == "screenings":
        if len(screenings) == 0:
            return "Any screenings submitted!"
        total_capacity = 0
        total_available_seats = 0
        total_reserved_seats = 0
        for screening_id in screenings:
            total_capacity += screenings[screening_id]["capacity"]
            total_available_seats += screenings[screening_id]["available_seats"]
            total_reserved_seats += screenings[screening_id]["capacity"] - screenings[screening_id]["available_seats"]
        return f"Total screenings : {len(screenings)}\nTotal capacity : {total_capacity}\ntotal available seats : {total_available_seats}\nTotal reserved seats : {total_reserved_seats}"
    if report_type == "movies":
        if len(movies) == 0:
            return "Any movies submitted!"
        for movie_id in movies:
            screening_count = 0
            movie_screening_capacity = 0
            movie_available_seats = 0
            for screening_id in screenings:
                if screenings[screening_id]["movie_id"] == movie_id:
                    screening_count += 1
                    movie_screening_capacity += screenings[screening_id]["capacity"]
                    movie_available_seats += screenings[screening_id]["available_seats"]
            print("Name :", movies[movie_id]["name"])
            print("Screening count :", screening_count)
            print("Capacity of this movie's screening :", movie_screening_capacity)
            print("Available seats of this movie's screening :", movie_available_seats)
        return f"Total movies :{len(movies)}\nReport showed successfully!"

def get_number(message):
    while True:
        try:
            number = int(input(message))
            return number
        except ValueError:
            print("Invalid input! Please enter a number.")

def main_menu():
    print("========== CINEMA MANAGEMENT SYSTEM ==========")
    while True:
        print("1. Add movie\n2. Register customer\n3. Add screening\n4. Show screening\n5. Add reservation\n6. Cancel reservations\n7. Find customer\n8. Customer reservation\n9. search movie\n10. Generate report\n0. Exit")
        choise = input("Choose an option : ")
        if choise not in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
            print("Invalid choise!")
            continue
        if choise == "0":
            print("Thank you for using Cinema Management System!")
            break
        if choise == "1":
            name = input("Enter movie name : ")
            genre = input("Enter movie genre : ")
            duration = get_number("Enter movie duration : ")
            age_rating = get_number("Enter movie age rating : ")
            result = add_movie(name, genre, duration, age_rating)
            print(result)
        elif choise == "2":
            name = input("Enter customer name:")
            phone = input("Enter customer phone :")
            result = register_customer(name, phone)
            print(result)
        elif choise == "3":
            movie_id = get_number("Enter movie id : ")
            date = input("Enter scriinig date : ")
            time = input("Enter screening time : ")
            ticket_price = get_number("Enter screening ticket price : ")
            capacity = get_number("Enter screening capacity : ")
            result = add_screening(movie_id, date, time, ticket_price, capacity)
            print(result)
        elif choise == "4":
            result = show_screening()
            print(result)
        elif choise == "5":
            screening_id = get_number("Enter screening ID : ")
            customer_id = get_number("Enter customer ID : ")
            ticket_count = get_number("Enter ticket count : ")
            result = add_reservation(screening_id, customer_id, ticket_count)
            print(result)
        elif choise == "6":
            reservation_id = get_number("Enter reservation ID : ")
            result = cancel_reservation(reservation_id)
            print(result)
        elif choise == "7":
            customer_id = get_number("Enter customer ID :")
            result = find_customer(customer_id)
            if result not in ["Customer not found!", "Invalid id."]:
                print("Customer ID :", customer_id)
                print("Name :", result["name"])
                print("Phone :", result["phone"])
            else:
                print(result)
        elif choise == "8":
            customer_id = get_number("Enter customer ID :")
            result = get_customer_reservation(customer_id)
            print(result)
        elif choise == "9":
            keyword = input("Enter keyword : ")
            result = search_movie(keyword)
            print(result)
        elif choise == "10":
            report_type = input("Enter report type : ")
            result = generate_report(report_type)
            print(result)
main()

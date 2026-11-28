customers = {
    101:{
        "name":"Ali Ahmadi",
        "phone":"09121112233"
    },
    102:{
        "name":"Sara Mohammadi",
        "phone":"09123334455"
    },
    103:{
        "name":"Reza Karimi",
        "phone":"09125556677"
    }
}
orders = {
    1001:{
        "service_id":1,
        "customer_id":101,
        "device":"Laptop",
        "problem":"Battery issue",
        "status":"pending",
        "cost":1500000
    },
    1002:{
        "service_id":2,
        "customer_id":102,
        "device":"Phone",
        "problem":"Broken screen",
        "status":"repairing",
        "cost":2500000
    },
    1003:{
        "service_id":3,
        "customer_id":103,
        "device":"Laptop",
        "problem":"Slow performance",
        "status":"completed",
        "cost":800000
    }
}
services = {
    1:{
        "name":"Battery replacement",
        "cost":1500000
    },
    2:{
        "name":"Screen replacement",
        "cost":2500000
    },
    3:{
        "name":"System optimization",
        "cost":800000
    }
}

def find_order(orders, order_id):
    if order_id in orders:
        return orders[order_id]
    else:
        return "Order not found"

def get_active_orders(orders):
    active_orders = {}
    for order_id in orders:
        if orders[order_id]["status"] in ["pending", "repairing"]:
            active_orders[order_id] = orders[order_id]
    return active_orders

def get_customer_orders(orders, customer_id):
    customer_orders = {}
    for order_id in orders:
        if orders[order_id]["customer_id"] == customer_id:
            customer_orders[order_id] = orders[order_id]
    return customer_orders

def update_order_status(orders, order_id, status):
    if order_id in orders and status in ["completed", "repairing", "pending"]:
        orders[order_id]["status"] = status
        return orders[order_id]
    else:
        return "Order ID or status is invalid."

def calculate_total_revenue(orders):
    total_revenue = 0
    for order_id in orders:
        if orders[order_id]["status"] == "completed":
            total_revenue += orders[order_id]["cost"]
    return total_revenue

def generate_business_report(orders):
    report = {}
    report["total_orders"] = len(orders)
    report["completed_orders"] = 0
    report["repairing_orders"] = 0
    report["pending_orders"] = 0
    for order_id in orders:
        if orders[order_id]["status"] == "completed":
            report["completed_orders"] += 1
        elif orders[order_id]["status"] == "repairing":
            report["repairing_orders"] += 1
        elif orders[order_id]["status"] == "pending":
            report["pending_orders"] += 1
    report["total_revenue"] = calculate_total_revenue(orders)
    return report

def add_customer(customers):
    max_id = 0
    for customer_id in customers:
        if customer_id > max_id:
            max_id = customer_id
    new_customer_id = max_id + 1
    name = input("Enter customer name : ")
    phone = input("Enter phone number : ")
    if phone == "" or len(phone) != 11 or name == "":
        return "Phone number or name is invalid"
    else:
        customers[new_customer_id] = {}
        customers[new_customer_id]["name"] = name
        customers[new_customer_id]["phone"] = phone
        return f"Customer registered successfully!  \nCustomer ID : {new_customer_id}"

def create_order(customers, orders, services):
    customer_id = int(input("Enter customer id : "))
    if customer_id not in customers:
        return "Customer ID does not exist."
    for service_id in services:
        print(service_id, services[service_id]["name"], "-", services[service_id]["cost"])
    selected_service = int(input("Choose service : "))
    if selected_service not in services:
        return "Selected service does not exist."
    devices = ["Laptop", "Phone", "Tablet", "Computer"]
    for index ,device in enumerate(devices):
        print(index+1, device)
    selected_device = int(input("Choose device : "))
    if not 1 <= selected_device <= len(devices):
        return "Selected device does not exist."
    device = devices[selected_device - 1]
    problem = input("Enter your device's problem : ")
    cost = services[selected_service]["cost"]
    max_id = 0
    for order_id in orders:
        if order_id > max_id:
            max_id = order_id
    new_order_id = max_id + 1
    orders[new_order_id] = {
        "service_id":selected_service,
        "customer_id":customer_id,
        "device":device,
        "problem":problem,
        "status":"pending",
        "cost":cost
    }
    return f"{orders[new_order_id]}\nOrder submitted successfully!"


def get_customer_report(customers, orders):
    customer_id = int(input("Enter customer ID : "))
    if customer_id not in customers:
        return "Entered customer ID does not exist. "
    else:
        report = {}
        report["customer_id"] = customer_id
        report["name"] = customers[customer_id]["name"]
        report["phone"] = customers[customer_id]["phone"]
        total_orders = 0
        completed_orders = 0
        repairing_orders = 0
        pending_orders = 0
        total_completed_cost = 0
        for order_id in orders:
            if orders[order_id]["customer_id"] == customer_id:
                total_orders += 1
                if orders[order_id]["status"] == "completed":
                    completed_orders += 1
                    total_completed_cost += orders[order_id]["cost"]
                elif orders[order_id]["status"] == "repairing":
                    repairing_orders += 1
                elif orders[order_id]["status"] == "pending":
                    pending_orders += 1
        report["total_orders"] = total_orders
        report["completed_orders"] = completed_orders
        report["repairing_orders"] = repairing_orders
        report["pending_orders"] = pending_orders
        report["total_completed_cost"] = total_completed_cost
        return report

def display_customer_report(report):
    if type(report) == str:
        return report
    else:
        print("========== CUSTOMER REPORT ==========")
        print(f"Customer ID: {report['customer_id']}")
        print(f"Name: {report['name']}")
        print(f"Phone: {report['phone']}")
        print("")
        print(f"Total orders: {report['total_orders']}")
        print(f"Completed orders: {report['completed_orders']}")
        print(f"Repairing orders: {report['repairing_orders']}")
        print(f"Pending orders: {report['pending_orders']}")
        print(f"Total completed cost: {report['total_completed_cost']}")
        print("====================================")
    return ""
display_customer_report(get_customer_report(customers, orders))

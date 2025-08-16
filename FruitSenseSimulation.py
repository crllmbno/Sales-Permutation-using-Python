import random

fruits = [
    {"name": "avocado", "price": 180, "unit": "kilo", "popularity": 4, "size": "medium"},
    {"name": "apple", "price": 35, "unit": "piece", "popularity": 6, "bulk": {"qty": 3, "price": 100}, "size": "medium"},
    {"name": "indian mango", "price": 50, "unit": "kilo", "popularity": 6, "size": "medium"},
    {"name": "ripe mango", "price": 160, "unit": "kilo", "popularity": 6, "size": "medium"},
    {"name": "unripe mango", "price": 150, "unit": "kilo", "popularity": 6, "size": "medium"},
    {"name": "papaya", "price": 60, "unit": "kilo", "popularity": 4, "size": "big"},
    {"name": "small melon", "price": 60, "unit": "kilo", "popularity": 4, "size": "medium"},
    {"name": "big melon", "price": 80, "unit": "kilo", "popularity": 4, "size": "big"},
    {"name": "pomelo", "price": 140, "unit": "kilo", "popularity": 4, "size": "big"},
    {"name": "lemon", "price": 20, "unit": "piece", "popularity": 4, "bulk": {"qty": 3, "price": 50}, "size": "small"},
    {"name": "orange", "price": 20, "unit": "piece", "popularity": 6, "size": "small"},
    {"name": "banana", "price": 60, "unit": "kilo", "popularity": 10, "size": "medium"},
    {"name": "tomato", "price": 45, "unit": "kilo", "popularity": 8, "size": "small"}
]


# Mapping to convert kilos to pieces (used only for tracking)
per_piece_equivalent = {
    "avocado": 39,
    "apple": 35,
    "indian mango": 10,
    "ripe mango": 32,
    "unripe mango": 30,
    "papaya": 30,
    "small melon": 30,
    "big melon": 40,
    "pomelo": 70,
    "lemon": 20,
    "orange": 20,
    "banana": 7,
    "tomato": 6
}


fruit_weights = [f["popularity"] for f in fruits]

def pick_day_type(max_great_days, current_great_days):
    if current_great_days < max_great_days:
        day_types = ["bad", "normal", "great"]
        weights = [0.7, 0.25, 0.05]
    else:
        day_types = ["bad", "normal"]
        weights = [0.75, 0.25]
    day_type = random.choices(day_types, weights=weights, k=1)[0]
    return day_type

def simulate_month_days(num_days=30, max_great_days=4):
    day_counts = {"bad": 0, "normal": 0, "great": 0}
    great_days_used = 0

    for _ in range(num_days):
        day_type = pick_day_type(max_great_days, great_days_used)
        if day_type == "great":
            great_days_used += 1
        day_counts[day_type] += 1

    return day_counts

counts = simulate_month_days()

# remove "#" to see simulation of days
print("Day counts in the month:")
print(f"Bad days: {counts['bad']}")
print(f"Normal days: {counts['normal']}")
print(f"Great days: {counts['great']}")

def get_customers_for_day(day_type):
    if day_type == "bad":
        return random.randint(8, 11)
    elif day_type == "normal":
        return random.randint(12, 20)
    elif day_type == "great":
        return random.randint(21, 35)

def simulate_one_day(day_type):
    customers = get_customers_for_day(day_type)
    print(f"Day type: {day_type}")
    print(f"Number of customers: {customers}")

def simulate_month_with_customers(num_days=30, max_great_days=4):
    great_days_used = 0
    month_data = []

    for _ in range(num_days):
        day_type = pick_day_type(max_great_days, great_days_used)
        if day_type == "great":
            great_days_used += 1

        customers = get_customers_for_day(day_type)
        month_data.append({"day_type": day_type, "customers": customers})

    return month_data

# Run simulation for the month
month_simulation = simulate_month_with_customers()

# Print results for the month
#for i, day in enumerate(month_simulation, start=1):
    #print(f"Day {i}: {day['day_type'].capitalize()} day, Customers: {day['customers']}")
    
def select_fruits():
    chosen_fruits = []
    # Choose first fruit
    first_fruit = random.choices(fruits, weights=fruit_weights, k=1)[0]
    chosen_fruits.append(first_fruit)
    # Decide if a second fruit is chosen (50% chance)
    second_fruit = None
    possible_second_fruits = [f for f in fruits if f["name"] != first_fruit["name"] and f["popularity"] != first_fruit["popularity"]]
    if possible_second_fruits and random.random() < 0.5:
        second_fruit = random.choice(possible_second_fruits)
        chosen_fruits.append(second_fruit)
    return chosen_fruits

def generate_quantity(fruit):
    if fruit["unit"] == "kilo":
        quantities = [0.25, 0.5, 0.75, 1.0]
        weights = [60, 25, 10, 5]  # sum to 100
        qty = random.choices(quantities, weights=weights, k=1)[0]
        return qty
    else:  # unit is piece
        quantities = [1, 2, 3]
        weights = [70, 20, 10]  # sum to 100
        qty = random.choices(quantities, weights=weights, k=1)[0]
        return qty

def calculate_cost(fruit, qty):
    if fruit["unit"] == "kilo":
        return round(fruit["price"] * qty, 2)
    else:
        if "bulk" in fruit and qty >= fruit["bulk"]["qty"]:
            # Calculate bulk + remaining individual
            bulk_sets = qty // fruit["bulk"]["qty"]
            remainder = qty % fruit["bulk"]["qty"]
            return round(bulk_sets * fruit["bulk"]["price"] + remainder * fruit["price"], 2)
        else:
            return round(fruit["price"] * qty, 2)
        
def adjust_quantity_for_spoilage(qty, valid_quantities):
    spoiled_qty = qty * (1 - 0.15)
    # Find max valid quantity <= spoiled_qty
    valid_qty = max([q for q in valid_quantities if q <= spoiled_qty], default=valid_quantities[0])
    return valid_qty

def simulate_customer_purchase(default_spoilage=0.15, scanned_spoilage=0.08):
    items = []
    total = 0
    scanned = random.random() < 0.7  # 70% of customers scan fruits

    spoilage_rate = scanned_spoilage if scanned else default_spoilage
    selected_fruits = select_fruits()

    for fruit in selected_fruits:
        qty = generate_quantity(fruit)
        if fruit["unit"] == "piece":
            adjusted_qty = int(qty * (1 - spoilage_rate))
            if adjusted_qty == 0:
                adjusted_qty = 1
        else:
            valid_quantities = [0.25, 0.5, 0.75, 1.0]
            adjusted_qty = adjust_quantity_for_spoilage(qty, valid_quantities)

        cost = calculate_cost(fruit, adjusted_qty)
        items.append({"fruit": fruit["name"], "qty": adjusted_qty, "unit": fruit["unit"], "cost": cost})
        total += cost

    return {
        "items": items,
        "total_cost": round(total, 2),
        "scanned": scanned
    }

# Simulate an example customer purchase
simulate_customer_purchase()

def simulate_daily_sales(day_type):
    customers = get_customers_for_day(day_type)
    daily_summary = {
        "total_revenue": 0,
        "total_customers": customers,
        "scanned_customers": 0,
        "non_scanned_customers": 0,
        "fruit_sales": {},  # fruit name -> total qty sold
    }
    
    for _ in range(customers):
        purchase = simulate_customer_purchase()
        daily_summary["total_revenue"] += purchase["total_cost"]

        if purchase["scanned"]:
            daily_summary["scanned_customers"] += 1
            for item in purchase["items"]:
                fruit = item["fruit"]
                if fruit in per_piece_equivalent:
                    if item["unit"] == "kilo":
                        pieces = round(item["qty"] * per_piece_equivalent[fruit])
                    else:
                        pieces = item["qty"]
                    scanned_fruit_counter[fruit] += pieces

        else:
            daily_summary["non_scanned_customers"] += 1
        
        for item in purchase["items"]:
            fruit = item["fruit"]
            qty = item["qty"]
            daily_summary["fruit_sales"][fruit] = daily_summary["fruit_sales"].get(fruit, 0) + qty

            if fruit in per_piece_equivalent:
                if item["unit"] == "kilo":
                    pieces = round(item["qty"] * per_piece_equivalent[fruit])
                else:
                    pieces = item["qty"]
                global_fruit_counter[fruit] += pieces

    daily_summary["total_revenue"] = round(daily_summary["total_revenue"], 2)
    return daily_summary

# Global tracker for total fruits sold in pieces
global_fruit_counter = {fruit["name"]: 0 for fruit in fruits}

scanned_fruit_counter = {fruit["name"]: 0 for fruit in fruits}  

def simulate_month_sales(num_days=30, max_great_days=4):
    great_days_used = 0
    month_sales = []
    total_revenue_month = 0

    for day in range(num_days):
        day_type = pick_day_type(max_great_days, great_days_used)
        if day_type == "great":
            great_days_used += 1

        daily_summary = simulate_daily_sales(day_type)
        total_revenue_month += daily_summary["total_revenue"]
        month_sales.append({
            "day": day + 1,
            "day_type": day_type,
            "total_revenue": daily_summary["total_revenue"],
            "total_customers": daily_summary["total_customers"],
            "fruit_sales": daily_summary["fruit_sales"],
        })

    return month_sales, total_revenue_month

# Run the monthly simulation and print results
monthly_sales_data, monthly_total_revenue = simulate_month_sales()

#for day_data in monthly_sales_data:
    #print(f"Day {day_data['day']}: {day_data['day_type'].capitalize()} day")
    #print(f"  Customers: {day_data['total_customers']}")
    #print(f"  Revenue: ₱{day_data['total_revenue']}")
    #print(f"  Fruit Sales: {day_data['fruit_sales']}")
    #print("-" * 30)

monthly_operating_cost = 1500 + 4000 + 6400
net_profit = monthly_total_revenue - monthly_operating_cost

print(f"Total revenue for the month: ₱{round(monthly_total_revenue, 2)}")
print(f"Net profit for the month: ₱{round(net_profit, 2)}")
print("\nTotal fruits sold this month (in pieces):")
for fruit, pieces in global_fruit_counter.items():
    print(f"{fruit.title()}: {pieces} pieces")
total_pieces_sold = sum(global_fruit_counter.values())
print(f"\nTotal fruits sold (all types combined): {total_pieces_sold} pieces")
print("\nFruitSense Spoilage Savings (scanned customers only):")

total_spoilage_avoided = 0
total_peso_saved = 0

for fruit in fruits:
    name = fruit["name"]
    scanned_pieces = scanned_fruit_counter[name]
    spoilage_saved = round(scanned_pieces * 0.15)
    peso_per_piece = round(fruit["price"] / per_piece_equivalent[name], 2)
    peso_saved = spoilage_saved * peso_per_piece

    print(f"{name.title()}: avoided spoilage of {spoilage_saved} pieces (₱{peso_saved:.2f} saved)")
    
    total_spoilage_avoided += spoilage_saved
    total_peso_saved += peso_saved

print(f"\nTOTAL spoilage avoided: {total_spoilage_avoided} pieces")
print(f"TOTAL peso saved from spoilage: ₱{total_peso_saved:.2f}")






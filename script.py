italian_food = ["Pasta Bolognese","Pepperoni pizza","Margerita pizza","Lasagna"]
indian_food = ["Curry" , "Chutney" , "Samosa" , "Naan"]
def find_meal (name, menu):
 return name if name in menu else None

def select_meal (name, food_type):
  if food_type == "Italian":
   return find_meal (name, italian_food)
  elif food_type == "Indian":
   return find_meal (name, indian_food)
  else:
    return
def display_available_meals (type_input):
  if type_input  == "Italian":
   print ("Available Italian Meals:")
   for meal in italian_food:
    print(meal)
  elif type_input == "Indian":
   print ("Available Indian Meals:")
   for meal in indian_food:
    print(meal)
  else: 
    print ("Invalid food type")

def create_summary (name, amount, food_type):
  order = select_meal(name, food_type)
  if order is not None:
    return f"You ordered {amount} {name}"
  else:
    return "Meal not Found"

print("Welcome to the Food Order Systems!")
type_input = input ("Choose your food type: ")
display_available_meals (type_input)

name_input = input ("Enter the name of the meal you want to order: ")
amount_input = int(input("Enter the quantity you want to order: ")) 

result = create_summary(name_input, amount_input, type_input)

print(result)

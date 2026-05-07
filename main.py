class TravelCostCalculator:
    def __init__(self):
        self.transport_types = ["car", "bus", "train", "plane"]
        self.food_types = ["fast_food", "mid_range", "fine_dining"]
        self.hotel_types = ["hostel", "budget", "mid_range", "luxury"]

    def calculate_transport_cost(self, transport_type, distance):
        if transport_type == "car":
            return distance * 0.5
        elif transport_type == "bus":
            return distance * 0.2
        elif transport_type == "train":
            return distance * 0.3
        elif transport_type == "plane":
            return distance * 0.8

    def calculate_food_cost(self, food_type, num_meals):
        if food_type == "fast_food":
            return num_meals * 5
        elif food_type == "mid_range":
            return num_meals * 10
        elif food_type == "fine_dining":
            return num_meals * 20

    def calculate_hotel_cost(self, hotel_type, num_nights):
        if hotel_type == "hostel":
            return num_nights * 10
        elif hotel_type == "budget":
            return num_nights * 20
        elif hotel_type == "mid_range":
            return num_nights * 30
        elif hotel_type == "luxury":
            return num_nights * 50

    def calculate_total_cost(self, transport_type, distance, food_type, num_meals, hotel_type, num_nights):
        transport_cost = self.calculate_transport_cost(transport_type, distance)
        food_cost = self.calculate_food_cost(food_type, num_meals)
        hotel_cost = self.calculate_hotel_cost(hotel_type, num_nights)
        return transport_cost + food_cost + hotel_cost

def main():
    calculator = TravelCostCalculator()
    print("Transport types:", calculator.transport_types)
    print("Food types:", calculator.food_types)
    print("Hotel types:", calculator.hotel_types)
    transport_type = input("Enter transport type: ")
    distance = float(input("Enter distance: "))
    food_type = input("Enter food type: ")
    num_meals = int(input("Enter number of meals: "))
    hotel_type = input("Enter hotel type: ")
    num_nights = int(input("Enter number of nights: "))
    total_cost = calculator.calculate_total_cost(transport_type, distance, food_type, num_meals, hotel_type, num_nights)
    print("Total cost:", total_cost)

def test_calculator():
    calculator = TravelCostCalculator()
    assert calculator.calculate_transport_cost("car", 100) == 50
    assert calculator.calculate_food_cost("fast_food", 3) == 15
    assert calculator.calculate_hotel_cost("hostel", 2) == 20
    assert calculator.calculate_total_cost("car", 100, "fast_food", 3, "hostel", 2) == 85

if __name__ == "__main__":
    main()
    test_calculator()
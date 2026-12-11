#Stefano Tamayo
#CMP-131
#Week 7
#Lab 1
#Shipping Charge Calculator
#10/25/26
print("=== Fast Freight Shipping Charge Calculator ===")

package_weight = float(input("Enter package weight in kg (over 0 up to 20): "))
while package_weight <= 0 or package_weight > 20:
    print("Invalid weight. Weight must be greater than 0 and no more than 20 kg.")
    package_weight = float(input("Enter package weight in kg (over 0 up to 20): "))

shipping_distance = int(input("Enter shipping distance in miles (10 to 3000): "))
while shipping_distance < 10 or shipping_distance > 3000:
    print("Invalid distance. Distance must be between 10 and 3000 miles.")
    shipping_distance = int(input("Enter shipping distance in miles (10 to 3000): "))

if package_weight <= 2:
    rate_per_500_miles = 1.10
elif package_weight <= 6:
    rate_per_500_miles = 2.20
elif package_weight <= 10:
    rate_per_500_miles = 3.70
else:
    rate_per_500_miles = 4.80

shipping_charge = rate_per_500_miles * (shipping_distance / 500)

print("--- Shipping Summary ---")
print(f"Package weight: {package_weight} kg")
print(f"Shipping distance: {shipping_distance} miles")
print(f"Rate per 500 miles: ${rate_per_500_miles:.2f}")
print(f"Total shipping charge: ${shipping_charge:.2f}")
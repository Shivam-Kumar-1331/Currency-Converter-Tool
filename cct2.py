# Importing necessary libraries
import requests
import logging

# Setup a log file to catch errors
# We use 'w' mode to overwrite the log file each time we run it
logging.basicConfig(filename='errors.log', level=logging.ERROR, format='%(asctime)s - %(message)s', filemode='w')

print("Libraries loaded!")

class CurrencyTool:
    def __init__(self, key):
        self.api_key = key
        # This is the base URL for the API
        self.url = f"https://v6.exchangerate-api.com/v6/{self.api_key}/latest/"

    def get_rate(self, base, target):
        # Create the full URL, e.g., .../latest/USD
        full_url = self.url + base
        
        try:
            # Send request to the API
            res = requests.get(full_url)
            data = res.json()
            
            # Check if the API said "success"
            if data['result'] == 'success':
                rates = data['conversion_rates']
                
                # Check if our target currency exists in the list
                if target in rates:
                    return rates[target]
                else:
                    print(f"Error: Currency '{target}' not found.")
                    return None
            else:
                print("Error: API request failed.")
                return None

        except Exception as e:
            # If something crashes (like no internet), save it to the log
            logging.error(str(e))
            print("Error: Could not connect to the API.")
            return None

    def calc_conversion(self, amount, rate):
        # Simple math
        return amount * rate

print("Class created successfully.")

# Your API Key
key = "9e899f0b5f7544ef9e56dc10"

# Create our tool object
tool = CurrencyTool(key)

print("--- Currency Converter (Type 'q' to quit) ---")

while True:
    try:
        # 1. Ask for Base Currency
        base = input("\nFrom Currency (e.g. USD): ").upper()
        if base == 'Q':
            print("Goodbye!")
            break
            
        # 2. Ask for Target Currency
        target = input("To Currency (e.g. EUR): ").upper()
        if target == 'Q':
            print("Goodbye!")
            break
            
        # 3. Ask for Amount
        amt_input = input("Amount: ")
        if amt_input.lower() == 'q':
            print("Goodbye!")
            break
            
        # Convert string to number
        amount = float(amt_input)
        
        # 4. Get the rate and calculate
        rate = tool.get_rate(base, target)
        
        if rate:
            final_val = tool.calc_conversion(amount, rate)
            
            # Print the result cleanly
            print(f"Result: {amount} {base} = {final_val:.2f} {target}")
            print(f"(Rate used: {rate})")

    except ValueError:
        print("Oops! Please enter a valid number for the amount.")
    except Exception as e:
        print("Something went wrong.")
        logging.error(e)
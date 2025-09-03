from collections import Counter
import csv
import os
import locale


def load_sales(filename):
    products = {}  #ordbok dictionary
    only_products = []

    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            product = row['Product']
            sales = float(row['Sales'])
            
            only_products.append(product)
            
            if product in products:
                products[product] += sales
            else:
                products[product] = sales
                
    return products, only_products
                
def analyze_sales_data(only_products, products):    
    #TODO: Hitta den mest sålda produkten, det kommer inte gå att använda  (TIPS! Använd Counter från collections)
    most_common_product = Counter(only_products)
    most_common_item = most_common_product.most_common(1)[0]
    
    
    #TODO: Hitta den mest lukrativa produkten med max: max(products, key=products.get)
    most_lucrative_product = 0
    
    print(f"Mest sålda produkt: {most_common_item[0]}, Antal: {most_common_item[1]}")
   # print(f"Mest lukrativa produkt: \"{most_lucrative_product}\" med försäljning på {locale.currency(0,grouping=True)}") #TODO: BONUS: kan du skapa en funktion som skriver ut rätt formaterad valuta istället för detta?

    return most_common_product

# Sätt språkinställning till svenska (Sverige) används för att skriva ut formaterad valuta
locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

os.system('cls')
products, only_products = load_sales('sales_data.csv')



analyze_sales_data(only_products, products)



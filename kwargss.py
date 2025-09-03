def pizza_entry(*toppings,**customer_info):
  # for key,value in customer_info.items():
    print("Toppings: ",toppings)
    print("Customer Info: ", customer_info)

pizza_entry("onion","cheese","Panner",name="Adarsh",age=99999)
import operations.OrderAnalysis as order
import operations.CustomerAnalysis as customer
import operations.ProductAnalysis as product
from operations.opcode import save_output

order_data = order.load_data()
customer_data = customer.load_data()
product_data=product.load_data()

operation = input("Enter operation: ")


if operation.startswith("order"):
   result=order.order_analysis(order_data, operation)
elif operation.startswith("customer"):
   result=customer.customer_analysis(customer_data, operation)
elif operation.startswith("product"):
   result=product.product_analysis(product_data,operation)

print(f"{result}")
save_output(result,operation)
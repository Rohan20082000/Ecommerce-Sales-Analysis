import pandas as pd 
from pathlib import Path

#====================================================================================
"""Function to load data"""
def load_data():

    data={}

    folder=Path("Input")

    for file in folder.glob("*.csv"):
        data[file.stem]=pd.read_csv(file) 

    return data 

data=load_data()
print(f"{data}")

#======================================================================================
"""Function to perform all the operations"""

def customer_analysis(data,operation):

    """Accessing the dictionary elements"""
    orders=data["orders"]
    product_orders=data["product_orders"]
    customers=data["customers"]
    products=data["products"]

#==================================================================
    """merged the tables"""
    merged=orders.merge(
        product_orders,
        on="order_id",
        how="inner"
    )
    merged=merged.merge(
        customers,
        on="customer_id",
        how="inner"
    )
    merged=merged.merge(
        products,
        on="product_id",
        how="inner"
    )
    merged["revenue"]=merged["quantity"]*merged["unit_price"]
    orders["order_date"]=pd.to_datetime(orders["order_date"])
    merged["order_date"]=pd.to_datetime(merged["order_date"])
#===========================================================================
    """conditions"""
    if operation =="customer_total":
        """Function to find total customers"""
        return(
            customers["customer_id"].count()
        ) 

    
    if operation == "customer_by_city":
        """Function to find customers by city"""
        return(
            customers.groupby(customers["city"].rename("CustomerCity"))
            .size()
            .reset_index(name="TotalCustomers")
        )

  
    if operation == "customer_top_ten_city":
        """Function to find top 10 cities"""
        return(
            customers.groupby("city")
            .size()
            .reset_index(name="TopCities")
            .sort_values(
                by="TopCities",
                ascending=False
            ).head(10)
        )

    elif operation=="customer_each_state":
        """Function to count customers in each state"""
        return(
              customers.groupby("state_province")
              .size()
              .reset_index(name="TotalState")
              .sort_values(
                  by="TotalState",
                  ascending=False
              ).head(10)
        )
    elif operation == "customer_citymaxcustomers":
        """Function to find the city with max customers"""
        return(
            customers.groupby("city")
            ['customer_id'].size()
            .reset_index(name="TotalCustomers")
            .sort_values(
                by="TotalCustomers",
                ascending=False
            ).head(10)
        )
    elif operation =="customer_orderspercust":
        """Function to count orders per customer"""
        return(
            orders.groupby("customer_id")
            ['order_id'].count()
            .reset_index(name="TotalOrders")
            .sort_values(
                by="TotalOrders",
                ascending=False
            ).head(10)
        )
  
    elif operation =="customer_revenue":
        """Function to find customer revenue"""
       
        return(
               merged.groupby(merged["customer_id"])
               ["revenue"].sum() 
               .reset_index(name="TotalRevenue")
               .sort_values(
                   by="TotalRevenue",
                   ascending=False
               )
        ) 

    elif operation == "customer_topcustbyrevenue":
       """Function to find top customer by revenue"""

       return(
           merged.groupby(merged["customer_id"].rename("Customerid"))
           ["revenue"].sum()
           .reset_index(name="TopCustomers")
           .sort_values(
               by="TopCustomers",
               ascending=False
           ).head(10)
       )


    elif operation =="customer_eachmonthcust":
     """Function to find number of orders per month for each customer"""

     return(
        merged.groupby(["customer_id",
                       merged["order_date"].dt.month.rename("OrderMonth")])
        ["order_id"].count() 
        .reset_index(name="NumberofOrders")
        .sort_values(
            by="customer_id",
            ascending=False
        )
    )

    # elif operation == "customer_first_order":
    #  """Customers whose first order occurred in each month.""" 
    #  return(
    #     merged.groupby(["customer_id",
    #                     merged["order_date"].dt.month.rename("OrderMonth")])
    #                     .min()
    #     .reset_index(name="FirstOrder")
    #  )
    elif operation == "customer_first_order":
     """First order date for each customer"""

    return (
        merged.groupby(["customer_id",
                       merged["order_date"].dt.year.rename("OrderYear"),
                       merged["order_date"].dt.month.rename("OrderMonth")])
        ["order_date"].min()
        .reset_index(name="FirstOrder")
    )

#=====================================================================================
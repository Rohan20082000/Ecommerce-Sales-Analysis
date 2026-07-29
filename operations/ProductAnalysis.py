import pandas as pd 
from pathlib import Path

#=========================================================
"""Function to load all csv files dynamically"""

def load_data():

    data={}

    folder=Path("Input")

    for file in folder.glob("*.csv"):
        data[file.stem]=pd.read_csv(file)

    return data

data=load_data()
print(f"{data}")

#==========================================================
"""Function to perform all the operations"""

def product_analysis(data,operation):

    """Access data from dictionary"""
    orders=data["orders"]
    product_orders=data["product_orders"]
    customers=data["customers"]
    products=data["products"]

#===================================================
    """merge all the tables"""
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
    orders["order_date"]=pd.to_datetime(orders["order_date"])
    merged["order_date"]=pd.to_datetime(merged["order_date"])
    merged["revenue"]=merged["quantity"]*merged["unit_price"]

 #========================================================================
    """conditions"""

    if operation =="product_total":
       """Total quantity sold for each product"""
       return (
           merged.groupby("product_id")
           ["quantity"].sum()
           .reset_index(name="TotalProducts")
           .sort_values(
               by="TotalProducts",
               ascending=False
           )
       )

    elif operation == "product_bycategory":
        """Function to find product by category"""
        return(
            products.groupby("product_type")
            ["product_id"].count()
            .reset_index(name="ByCategory")
        ) 

    elif operation == "product_topcategories":
        """Function to find top 10 categories"""
        return(
            products.groupby("product_type")
            ["product_id"].count()
            .reset_index(name="TopCategories")
            .sort_values(
                by="TopCategories",
                ascending=False
            ).head(10)
        )

    elif operation == "product_mostexpensive":
        """Function to find mostexpensive product"""
        return(
            products.sort_values(
                by="product_name",
                ascending=False
            ).head(1)
        )
    elif operation== "product_average_price":
        """Function to find each product average price"""
        return(
              merged.groupby("product_name")
              ["unit_price"].mean()
             .reset_index(name="Avg_Price")
        )

    elif operation == "product_top_selling":
        """Function to find top selling products"""
        return(
            merged.groupby("product_name")
            ["quantity"].sum()
            .reset_index(name="TopsellingProduct")
            .sort_values(
                by="TopsellingProduct",
                ascending=False
            ).head(10)
        )
    
    elif operation == "product_revenue":
        """Function to find the total revenue for each product"""
        return(
            merged.groupby("product_name")
            ["revenue"].sum()
            .reset_index(name="TotalRevenue")
        )
    
    
    elif operation == "product_avg_revenue":
        """function to find average revenue of the product"""
        revenue=(
            merged.groupby("product_name")
            ["revenue"].sum()
            .reset_index(name="ProductRevenue")
        )
        return(
              revenue.groupby("product_name")
              ["ProductRevenue"].mean()
              .reset_index(name="Avg_Revenue")
        )
    elif operation == "product_monthlysales":
        """Function to find monthly product sales"""
        return(
            merged.groupby([merged["order_date"].dt.year.rename("OrderYear"),
                            merged["order_date"].dt.month.rename("OrderMonth"),
                            "product_name"])
            ["quantity"].sum()
            .reset_index(name="TotalQuantity")
        )

    elif operation == "product_monthlyrevenue":
        """Function to find Monthly Revenue"""
        return(
               merged.groupby([merged["order_date"].dt.year.rename("YearOrders"),
                               merged["order_date"].dt.month.rename("MonthOrders"),
                               "product_name"])
               ["revenue"].sum()
               .reset_index(name="TotalRevenue")
        )

    elif operation == "product_highest_month":
        """Function to find highest selling month"""
        return(
            merged.groupby([merged["order_date"].dt.year.rename("OrderYears"),
                           merged["order_date"].dt.month.rename("orderMonth"),
                           "product_name"])
            ["quantity"].sum()
            .reset_index(name="HighestSell")
            .sort_values(
                by="HighestSell",
                ascending=False
            ).head(1)
        )

    elif operation == "product_customer":
        """Function to find Customers Per Product"""
        return(
            merged.groupby("product_name")
            ["customer_id"].count()
            .reset_index(name="TotalCustomers")
        )

    elif operation == "product_most_purchased":
        """Function to find most purchased product"""
        return(
             merged.groupby("product_name")
             ["quantity"].sum()
             .reset_index(name="TotalPurchaseCount")
             .sort_values(
                 by="TotalPurchaseCount",
                 ascending=False
             ).head(1)

         )

   

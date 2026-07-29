import pandas as pd
from pathlib import Path

#===============================================================================
"""Function to read files"""

def load_data():
    """
    Automatically reads all CSV files from the 'files' folder
    and returns them as a dictionary of DataFrames.
    """

    data = {}

    folder = Path("Input")

    for file in folder.glob("*.csv"):
        data[file.stem] = pd.read_csv(file)

    return data 

data=load_data()

print(f"{data}")

#===================================================================================
"""function to perform all the operations"""

def order_analysis(data,operation):

   """Accessing the data from dictionary"""
   orders=data["orders"]
   product_orders=data["product_orders"]
   customers=data["customers"]
   products=data["products"]

#=========================================================================
   """Merged all the tables"""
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

#==================================================================================
   """Created the column revenue and converted order_date into datetime format"""

   merged["revenue"]=merged["quantity"]*merged["unit_price"]
   orders["order_date"]=pd.to_datetime(orders["order_date"])
   merged["order_date"]=pd.to_datetime(merged["order_date"])


#==================================================================================
   """Applied the conditions and performed the operations"""


   if operation=='order_year_orders':
    """Function for finding total orders per year"""
    return(
         orders.groupby(orders['order_date'].dt.year)
         ["order_id"].count()
         .reset_index(name="TotalOrders")
         .rename(columns={"order_date":"OrderYear"}) 
         )


   elif operation=="order_month_orders":
      """Function to find total orders per month and year"""

      return(
          orders.groupby([orders["order_date"].dt.year.rename("OrderYear"), 
                          orders["order_date"].dt.month.rename("OrderMonth")])
          ["order_id"].count()
          .reset_index(name="TotalOrders")
      )

   
   elif operation == "order_avg_year_orders":
      """Function to find the average orders per year""" 

      monthly=(
          orders.groupby([orders['order_date'].dt.year.rename("OrderYear"),
                          orders['order_date'].dt.month.rename("OrderMonth")])
          ['order_id'].count()
          .reset_index(name="TotalOrders")
      )
      return(
         monthly.groupby('OrderYear')
         ['TotalOrders'].mean()
         .reset_index(name="AvgOrders")
      )
   

   elif operation == "order_year_revenue":
      """Function to count total revenue per year"""
      return(
           merged.groupby(merged['order_date'].dt.year.rename("OrderYear"))
           ["revenue"].sum()
           .reset_index(name="TotalRevenue")

      )

   
   elif operation =="order_month_revenue":
      """Function to count total revenue per Month"""

      return(
          merged.groupby([merged['order_date'].dt.year.rename("OrderYear"),
                          merged['order_date'].dt.month.rename("orderMonth")])
          ["revenue"].sum()
          .reset_index(name="TotalRevenue")
      )

   
   elif operation =="order_highest_month_revenue":
      """Function to find the month with the highest revenue"""

      result=(
          merged.groupby([merged["order_date"].dt.year.rename("OrderYear"),
                          merged["order_date"].dt.month.rename("OrderMonth")])
          ["revenue"].sum()
          .reset_index(name="TotalRevenue")
      )
      return result.sort_values(
         by="TotalRevenue",
         ascending=False
      ).head(1)

   

   elif operation == "order_highest_year_revenue":
      """Function to find the year with the highest revenue"""

      revenue=(
         merged.groupby(merged["order_date"].dt.year.rename("OrderYear"))
         ["revenue"].sum()
         .reset_index(name="TotalRevenue")
      )
      return revenue.sort_values(
         by="TotalRevenue",
         ascending=False
      ).head(1)
   

   elif operation == "order_daily_orders":
      """Function to find daily orders"""

      result=(
         orders.groupby([orders['order_date'].dt.year.rename("OrderYear"),
                         orders['order_date'].dt.month.rename("OrderMonth"),
                         orders['order_date'].dt.day.rename("OrderDay")])
        ['order_id'].count() 
        .reset_index(name="TotalOrders")
      )
      return result.sort_values(
         ["OrderYear","OrderMonth","OrderDay"]
      )

      
   elif operation == "order_daily_revenue":
      """Function to find the daily revenue"""

      result=(
         merged.groupby([merged["order_date"].dt.year.rename("OrderYear"),
                         merged["order_date"].dt.month.rename("OrderMonth"),
                         merged["order_date"].dt.day.rename("OrderDay")])
        ["revenue"].sum()
        .reset_index(name="TotalRevenue")
      )
      return result.sort_values(
         ["OrderYear","OrderMonth","OrderDay"]
      )
   

   elif operation=="order_highest_orders":
      """Function to find highest orders"""
      result=(
         orders.groupby([orders["order_date"].dt.year.rename("OrderYears"),
                      orders["order_date"].dt.month.rename("OrderMonth")])
        ["order_id"].count()
        .reset_index(name="Highest_Orders")
      )
      return result.sort_values(
         by="Highest_Orders",
         ascending=False,
      ).head(1)
   


   elif operation =="order_weekly_analysis":
      return(
         orders.groupby([orders["order_date"].dt.year.rename("OrderYear"),
                         orders["order_date"].dt.isocalendar().week.rename("OrderWeek")])
         ["order_id"].count()
         .reset_index(name="WeeklyOrders")
         .sort_values(["OrderYear","OrderWeek"])
      )

#====================================================================================

operation=input("Enter Operation:")
print(order_analysis(data,operation))

      
      
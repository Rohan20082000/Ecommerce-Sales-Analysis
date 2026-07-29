import pandas as pd 
from pathlib import Path 

def save_output(result,operation):

    output_folder=Path("output")

    if operation.startswith("order"):
        folder=output_folder/"orders"
    elif operation.startswith("customer"):
        folder=output_folder/"customers"
    elif operation.startswith("product"):
        folder=output_folder/"products"

    """ckeck file exists or not"""
    folder.mkdir(parents=True,exist_ok=True)

    """save operation as .csv file"""
    output_file=folder/f"{operation}.csv"


    """check datatype"""
    if isinstance(result,pd.DataFrame):
        result.to_csv(output_file,index=False)
    elif isinstance(result,pd.Series):
        result.to_frame().to_csv(output_file,index=False)

  
    else:
     pd.DataFrame({"Result":[result]}).to_csv(output_file,index=False)

    print(f"Operation saved successfully")
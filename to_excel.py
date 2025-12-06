import pandas as pd
import os
from openpyxl import load_workbook

def save_to_excel(name, data):
    df = pd.DataFrame(data)
    file_name = name
    current_directory = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_directory, file_name)

    # df.fillna("", inplace=True)

    if os.path.exists(file_path):
        # df.to_excel(file_path, mode= 'a', index= False, header= False)
        # print("Data Appended Successfully")
        with pd.ExcelWriter(file_path, engine='openpyxl', mode='a', if_sheet_exists='overlay') as writer:
            # Write data to the first sheet, starting from the end of existing data
            df.to_excel(writer, sheet_name="Sheet1", index=False, header=False,
                        startrow=writer.sheets["Sheet1"].max_row)
        print("Data appended successfully.")

    else:
        # df.to_excel(file_path, index=False, encoding="utf-8-sig")
        df.to_excel(file_path, index=False)
        print("Created new File Successfully")
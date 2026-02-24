import pandas as pd
import numpy as np
import warnings
from pandas.errors import DtypeWarning
warnings.filterwarnings("ignore", category=DtypeWarning)

# Function that loads the csv file, fixes values, and returns data as a DataFrame object
def load_data():
    # 1. Define file name and colum labels that exist in the file
    csv_file_path = "data.csv"
    column_names = [
        "Time",
        "Throttle_Pot1",
        "Throttle_Pot2",
        "Brake_Transducer1",
        "Brake_Transducer2",
        "RTD_Button",
        "BSPD_Current",
        "Steering_Sensor",
        "IR_POS_ACTIVE",
        "IR_NEG_ACTIVE",
        "PRECHARGE_ACTIVE",
        "IMD_ERROR",
        "BMS_ERROR",
        "SDC_ACTIVE",
        "BYTE1",
        "ERROR_CODE",
        "HV_HALL_CURRENT",
        "INSULATION_Kohms_MEASUREMENT",
        "CELL_TEMP_LOW",
        "CELL_TEMP_AVG",
        "CELL_TEMP_HIGH",
        "CELL_VOLTAGE_LOW",
        "CELL_VOLTAGE_AVG",
        "CELL_VOLTAGE_HIGH",
        "PACK_VOLTAGE",
        "DC_BUS_CURRENT",
        "INV_Motor_Speed",
        "INV_Motor_Temp",
        "DC_LINK_VOLTAGE"
    ]

    # 2. Load the file with error handling
    try:
        df = pd.read_csv(csv_file_path, names=column_names, header=None)
    except FileNotFoundError:
        print("Error: File not found.")
        exit(1)

    # 3. Index the file by time, where each row is 50ms of data.
    df.index = pd.date_range(start='00:00:00', periods=len(df), freq='50ms')

    # 4. Convert the datatypes of all data to numeric values
    df = df.apply(pd.to_numeric, errors='coerce')

    # 5. Convert erroneous unsigned values to signed
    signed_cols = ['INV_Motor_Speed', 'DC_BUS_CURRENT', 'HV_HALL_CURRENT', 'BSPD_Current', 'Steering_Sensor']
    for col in signed_cols:
        if col in df.columns:
            # If > 32767, subtract 65536 to make it negative
            df[col] = np.where(df[col] > 32767, df[col] - 65536, df[col])
    return df
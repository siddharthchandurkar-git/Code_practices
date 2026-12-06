# df.head approach
import pandas as pd

def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees.head(3)

# slicing method
def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees[0:3]

# using iloc
def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees.iloc[:3]

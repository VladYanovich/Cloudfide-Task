import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str):
    if re.search(r"[^a-zA-Z0-9_+\-*]", role.replace(" ", "")) or re.search(r"[^a-zA-Z_]", new_column):
        return pd.DataFrame([])
    operator = [i for i in ["+", "-", "*"] if i in role]
    if not operator:
        return pd.DataFrame([])
    else:
        operator = operator[0]
    first_column, second_column = role.split(operator)[0].strip(), role.split(operator)[1].strip()
    if first_column not in df.columns or second_column not in df.columns:
        return pd.DataFrame([])
    df[new_column] = df.eval(f"{first_column} {operator} {second_column}")
    return df
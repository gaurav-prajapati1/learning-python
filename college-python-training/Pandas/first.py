import pandas as pd

dict = {
    "name": ["Ram","Shyam","Mohan"],
    "marks":[43,45,67],
    "sports":["cricket", "Volleyball","Hockey"]
}

School = pd.DataFrame(dict)
print(School)
School.to_csv('School.csv')
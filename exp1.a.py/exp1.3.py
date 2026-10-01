import pandas as pd

data = {
    "RollNo": [101, 102, 103,104,105],
    "Name": ["chowdi","manju","kani","hemanth","chinmai"],
    "Department": ["Ds","It","ECE","Ds","CSE"],
    "Marks": [87,91,92,98,90]
}

df = pd.DataFrame(data)
print(df)
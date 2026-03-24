import pandas as pd

#                            BASIC OF PANDAS
lista = ["jessica","vin diesel","num sei","giovanna"]
titled_column = {"names":lista,
                 "value":[27, 2.99, 3.42, 6.66],
                 "debt":[2,10,3.42,6.66]}
#print the complete data
data = pd.DataFrame(titled_column)
print(data)
#print one collumn  
print(data["value"])
#print a value of a column
print(data["debt"][1])
print(data.iloc[1]["debt"])
#print/select a line
print(data.iloc[2])
#add a new collumn with datas of the previolys 
total = []
for i in range(len(data)):
    totalT = data["value"][i] - data["debt"][i]
    total.append(totalT)
data["total"] = total
print(data)
#or
data["total2"] = data["value"] - data["debt"]
print(data)

###################################################################################################
#create files
data.to_csv("data.csv",sep=";")

#read files
#data2 = pd.read_csv("data.cvs")
#print(data2)

####################################################################################################
#?
#print(data[data["name"] == "vin diesel"])

#replace a value(obviolys)
data = data.replace("giovanna","tulio")
print(data)

#remove a column("axis=0"==lines;"axis=1"==column)
data = data.drop("total2",axis=1)
data = data.drop([0],axis=0)
#or
data = data.iloc[0:3]
print(data)

#####################################################################################################
#add new lines
new = {"names":"aldebaron",
       "value":3,
       "debt":5,
       "total":3-5}
data.loc[len(data)] = new
print(data)

####################################################################################################
#remove duplication
data = data.drop_duplicates(subset="total")
print(data)


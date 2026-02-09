#Casting merubah tipe data ke tipe data yg lain

data_int = 9
data_float = float(data_int) 
#merubah data int ke float
print("data = ", data_int, ", type =", type(data_int))
print("data = ", data_float, ", type =", type(data_float))

data_int = 10 
print("data =", data_int, " type =", type(data_int))
data_bool = bool(data_int) #merubah data int ke bool
print("data =", data_bool, " type =", type(data_bool))
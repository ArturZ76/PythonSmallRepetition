my_months_list = ["January", "February","March"]
print(my_months_list[0])

my_months_list.append("April")
print(my_months_list)

my_months_list.insert(1, "false_month") #add new value to specific index
print(my_months_list)

my_months_list.extend(["May", "June"]) #add new values to the end of list
print(my_months_list)

my_months_list.remove("false_month")#delete pointed value
print(my_months_list)

last_month = my_months_list.pop()#erase last elemen tand asign it to variable
print(last_month)
print(my_months_list)

# my_months_list.clear() #clearing whole list

print(my_months_list.index("March")) #find index of value

my_months_list.sort() #sorting alphabeticaly
# exercie 3
# in this exercie we check the fruit list and find which fruit is how much in the list
fru_list=['apple','banana','mango','banana','mango','apple','civi']
# unique_items=set(fru_list)
# print(len(unique_items))
e={}
for item in fru_list:
    
    if item not in e:
        e[item]=1
    elif item in e:
        e[item]+=1
print(e)
# exercise 1
# in this exercise it take user monthly salary and find user yearly salary as output 
mon_sla=int(input("enter monthly salary : "))
# mon_sla=int(mon_sla)
if type(mon_sla) == int:
    print(f"your yearly salary is : {mon_sla*12}")
else:
    print("you type string like words ")
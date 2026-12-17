saving_month=50
#"d:\Rupp_PyThon\lesson1.py"
total=0
#total = saving_month*12
interest=0
for i in range(12):
  total+=saving_month
  total_interest=total*0.03/12
  total+=total_interest

totalmoney=total
print(totalmoney)

print("Dalish sl nita")
    
import csv
class portfolio:
	prices={"AAPL":180,
		"TSLA":250,
		"GOOG":140,
		"MSFT":300,
		"META":500,
		"IBM":180,
		"NFLX":650
		}
	def __init__(self):
		self.data=[]
	def addstock(self):
		name=input("Stock name: " ).upper()
		qty=int(input("Quantity: "))
		if name in self.prices:
			value=self.prices[name]*qty
			self.data.append([name,qty,self.prices[name],value])
			print("Added succesfully")
	def show(self):
		if not self.data:
			print("No stocks added")
			return 
		total=0
		print("\nStock Portfolio")
		print("===============")
		for item in self.data:
			print(item[0],"|qty",item[1],"|Price",item[2],"|Value",item[3])
			total+=item[3]
			print("Total investment =",total)
	def save(self):
		with open("portfolio.csv","w",newline="")as file:
			writer=csv.writer(file)
			writer.writerow(["Stock","Quantity","Price","Value"])
			writer.writerows(self.data)
p=portfolio()
while True:
	print("\n1.Add")
	print("2.view portfolio")
	print("3.save")
	print("4.exit\n")
	choice=input("Choice: ")
	if choice=="1":
		p.addstock()
	elif choice=="2":
		p.show()
	elif choice=="3":
		p.save()
		print("saved")
	elif choice=="4":
		break;
	else:
		print("Invalid choice")

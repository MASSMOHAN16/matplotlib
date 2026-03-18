import matplotlib.pyplot as plt

# Data
Months = ['Jan','Feb','Mar','Apr','May','Jun']
Sales_A = [200, 250, 300, 280, 350, 400]
Sales_B = [180, 220, 260, 300, 330, 370]

Ad_Spend = [10, 20, 30, 40, 50, 60]
Sales_Scatter = [100, 150, 200, 260, 300, 360]

Categories = ['Electronics','Clothing','Food','Furniture']
Revenue = [500, 300, 400, 350]

Regions = ['North','South','East','West']
Region_Sales = [30, 25, 20, 25]

# Create Dashboard
plt.figure(figsize=(12,8))

plt.subplot(2,2,1)
plt.plot(Months, Sales_A, marker='s', ms=10, mec='r', mfc='y',
         linestyle='dotted', color='g', label='Sales A')
plt.plot(Months, Sales_B, marker='o', ms=10, mec='b', mfc='c',
         linestyle='--', color='m', label='Sales B')
plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Monthly Sales (Line Chart)")
plt.grid(True)
plt.legend()


plt.subplot(2,2,3)
plt.scatter(Ad_Spend, Sales_Scatter, color='b', marker='o', s=100, label='Sales vs Ads')
plt.xlabel("Ad Spend")
plt.ylabel("Sales")
plt.title("Ad Spend vs Sales (Scatter)")
plt.grid(True)
plt.legend()

plt.subplot(2,2,2)
plt.bar(Categories, Revenue, color=['g','b','r','c'])
plt.xlabel("Categories")
plt.ylabel("Revenue")
plt.title("Product Category Comparison (Bar Chart)")
plt.grid(True)
plt.subplot(2,2,4)
plt.pie(Region_Sales, labels=Regions, autopct='%1.1f%%', startangle=90)
plt.title("Regional Sales Distribution (Pie Chart)")

plt.suptitle("Sales Performance Dashboard", fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()
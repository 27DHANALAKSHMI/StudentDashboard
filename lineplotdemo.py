import matplotlib.pyplot as plt

Student =["Poornima","Rishi", "Anu", "Ravi"]
hours  =[10,8,12,6]
# Create Link plot
plt.plot(Student,hours,color="red", linewidth=3,linestyle="--",marker="o")
plt.title("Student study Hours")
plt.xlabel("Student Name")
plt.ylabel("Student Hours" )
#Display Chart
plt.show()
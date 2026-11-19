import matplotlib.pyplot as plt        
x = [1,2,3,4]
y = [2,9,1,3]

fig, ax = plt.subplots()
ax.plot(x,y)
ax.set_xlabel ("X-axis")
ax.set_xlabel ("Y-axis")
ax.set_title("Simple line plot")
plt.show()


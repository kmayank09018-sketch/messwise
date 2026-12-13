import numpy as np
import matplotlib.pyplot as plt
x = np.array([1,2,3,4,5])
y = np.array([10,20,15,30,25])
plt.bar(x,y,color = "green")
plt.title("first graph")
plt.xlabel("subject")
plt.ylabel("Marks")
plt.show()

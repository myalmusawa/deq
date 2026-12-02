import matplotlib.pyplot as plt
plt.plot(t, T, "o-", label="coffee")    # points joined by lines
plt.xlabel("t (min)"); plt.ylabel("T (C)"); plt.legend()
plt.savefig("coffee.pdf")               # to a file
plt.show()                              # on the screen

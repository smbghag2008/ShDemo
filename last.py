
import matplotlib.pyplot as m

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

# 1. Line Plot
m.subplot(2, 2, 1)
m.plot(x, y)
m.title("Line Plot")

# 2. Bar Plot
m.subplot(2, 2, 2)
m.bar(x, y)
m.title("Bar Plot")

# 3. Scatter Plot
m.subplot(2, 2, 3)
m.scatter(x, y)
m.title("Scatter Plot")

# 4. Histogram
m.subplot(2, 2, 4)
m.hist(y)
m.title("Histogram")

m.tight_layout()
m.show()

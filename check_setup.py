import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

print("Python :", sys.version.split()[0])
print("numpy :", np.__version__)
print("pandas :", pd.__version__)
print("matplotlib :", matplotlib.__version__)
print("25EC01052...")
print("Sathvik")
print("Date of Birth : 07/05/2008")
plt.plot([0,1,2,3],[0,1,4,9], marker="o")
plt.title("If you can see this window,the setup works")
plt.xlabel("Time"); plt.ylabel("x squared")
plt.grid(True)
plt.show()
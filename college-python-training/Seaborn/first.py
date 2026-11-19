import seaborn as sns
import matplotlib.pyplot as plt
# import pandas as pd

# data = {
#     "subject": ["Python", "Java", "C++", "SQL"],
#     "marks": [99, 98, 97, 96]
# }

# df = pd.DataFrame(data)

# sns.barplot(x="subject", y="marks", data=df)

# plt.show()



# # For creating a Histogram in graph:-

# import seaborn as sns
# import matplotlib.pyplot as plt

# marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]

# sns.histplot(marks)
# plt.show()


# For creating a count chart 

data = {
    "Gender" : ["M","F","F","M","M","F","M"]
}
sns.countplot (x="Gender", data=data)
plt.show()
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


data = [
    (1,  "ExtraTreesClassifier",          0.770),
    (2,  "QuadraticDiscriminantAnalysis", 0.705),
    (3,  "RandomForestClassifier",        0.663),
    (4,  "LinearDiscriminantAnalysis",    0.654),
    (5,  "RidgeClassifier",               0.651),
    (6,  "BernoulliNB",                   0.617),
    (7,  "GaussianNB",                    0.586),
    (8,  "ExtraTreeClassifier",           0.582),
    (9,  "LinearSVC",                     0.580),
    (10, "LogisticRegression",            0.578),
    (10, "SGDClassifier",                 0.578),  
    (12, "MLPClassifier",                 0.568),
    (13, "VotingClassifier",              0.563),
    (13, "Perceptron",                    0.563),  
    (15, "XGBClassifier",                 0.552),
    (16, "AdaBoostClassifier",            0.510),
    (17, "PassiveAggressiveClassifier",   0.498),
    (18, "NearestCentroid",              0.496),
    (19, "BaggingClassifier",             0.453),
    (20, "KNeighborsClassifier",          0.435),
    (21, "DecisionTreeClassifier",        0.432),
    (22, "GradientBoostingClassifier",    0.430),
    (23, "SVC",                           0.420),
]

df = pd.DataFrame(data, columns=["Rank", "Model", "Accuracy"])

df_sorted = df.sort_values("Accuracy", ascending=False)

sns.set_theme(style="whitegrid")

plt.figure(figsize=(10, 6))
ax = sns.barplot(x="Accuracy", y="Model", data=df_sorted, palette="Blues_d")

for i, row in df_sorted.iterrows():
    ax.text(
        row["Accuracy"] + 0.005,      
        df_sorted.index.get_loc(i),   
        f"{row['Accuracy']:.3f}",     
        color="black",
        va="center"
    )

plt.title("Out Domain (all data) - Aggregate Accuracy")
plt.xlabel("Accuracy")
plt.ylabel("Model")

plt.xlim(0, 1.05)  
plt.tight_layout()
plt.show()
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


data = [
    (1,  "XGBClassifier",                  0.99),
    (1,  "ExtraTreesClassifier",           0.99),
    (1,  "MLPClassifier",                  0.99),
    (4,  "LinearSVC",                      0.98),
    (4,  "RandomForestClassifier",         0.98),
    (4,  "LinearDiscriminantAnalysis",     0.98),
    (7,  "LogisticRegression",             0.97),
    (7,  "BaggingClassifier",              0.97),
    (7,  "VotingClassifier",               0.97),
    (10, "DecisionTreeClassifier",         0.96),
    (11, "GradientBoostingClassifier",     0.95),
    (12, "AdaBoostClassifier",             0.94),
    (13, "ExtraTreeClassifier",            0.91),
    (14, "BernoulliNB",                    0.90),
    (15, "KNeighborsClassifier",           0.89),
    (16, "SVC",                            0.88),
    (17, "QuadraticDiscriminantAnalysis",  0.85),
    (18, "GaussianNB",                     0.82),
    (19, "PassiveAggressiveClassifier",    0.80),
    (20, "SGDClassifier",                  0.74),
    (21, "NearestCentroid",               0.73),
    (22, "Perceptron",                     0.52),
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
        f"{row['Accuracy']:.2f}",
        color="black",
        va="center"
    )


plt.title("Model Accuracy Comparison")
plt.xlabel("Accuracy")
plt.ylabel("Model")

plt.xlim(0, 1.05)  
plt.tight_layout()
plt.show()   
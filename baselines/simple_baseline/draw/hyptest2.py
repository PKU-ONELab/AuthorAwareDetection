import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

significance = {
    "KNeighborsClassifier": {
        "Sex": True,  # p=1.0812e-04
        "cefr": True,  # p=8.9973e-08
        "academic_genre": True,   # p=1.3181e-05
        "language_env": True      # p=4.6771e-02
    },
    "LogisticRegression": {
        "Sex": False, # p=8.0976e-01
        "cefr": True, # p=3.6569e-08
        "academic_genre": False,  # p=4.1638e-01
        "language_env": True      # p=2.1791e-07
    },
    "XGBClassifier": {
        "Sex": False, # p=1.4900e-01
        "cefr": True, # p=1.0422e-11
        "academic_genre": True,   # p=9.0291e-03
        "language_env": True      # p=1.9152e-03
    },
    "SVC": {
        "Sex": True,  # p=9.1954e-05
        "cefr": True, # p=8.9432e-03
        "academic_genre": False,  # p=7.2526e-02
        "language_env": False     # p=1.7158e-01
    },
    "LinearSVC": {
        "Sex": True,  # p=3.9144e-03
        "cefr": True, # p=5.4780e-09
        "academic_genre": True,   # p=1.1803e-05
        "language_env": True      # p=2.9476e-06
    },
    "DecisionTreeClassifier": {
        "Sex": True,   # p=1.9351e-03
        "cefr": True,  # p=1.4025e-07
        "academic_genre": False,  # p=9.4821e-02
        "language_env": False     # p=4.9355e-01
    },
    "RandomForestClassifier": {
        "Sex": True,   # p=1.6770e-06
        "cefr": True,  # p=1.2241e-37
        "academic_genre": True,   # p=1.2955e-03
        "language_env": True      # p=3.2184e-41
    },
    "GradientBoostingClassifier": {
        "Sex": True,   # p=1.2898e-04
        "cefr": True,  # p=5.4343e-08
        "academic_genre": False,  # p=7.2877e-02
        "language_env": False     # p=5.8886e-01
    },
    "AdaBoostClassifier": {
        "Sex": True,   # p=1.9443e-05
        "cefr": True,  # p=3.1203e-12
        "academic_genre": True,   # p=1.0475e-02
        "language_env": True      # p=5.8702e-06
    },
    "BaggingClassifier": {
        "Sex": True,   # p=3.6564e-04
        "cefr": True,  # p=1.6475e-07
        "academic_genre": True,   # p=6.8191e-05
        "language_env": True      # p=6.9971e-07
    },
    "ExtraTreesClassifier": {
        "Sex": True,   # p=3.4535e-08
        "cefr": True,  # p=3.5969e-41
        "academic_genre": False,  # p=1.8329e-01
        "language_env": True      # p=6.4051e-51
    },
    "NearestCentroid": {
        "Sex": False,  # p=1.6347e-01
        "cefr": True,  # p=1.6277e-02
        "academic_genre": False,  # p=8.5258e-01
        "language_env": False     # p=2.1451e-01
    },
    "RidgeClassifier": {
        "Sex": False,  # p=4.7293e-01
        "cefr": True,  # p=8.2609e-30
        "academic_genre": True,   # p=5.6698e-06
        "language_env": True      # p=1.4114e-19
    },
    "SGDClassifier": {
        "Sex": False,  # p=6.0741e-01
        "cefr": True,  # p=4.0857e-52
        "academic_genre": True,   # p=1.4985e-03
        "language_env": True      # p=9.8119e-64
    },
    "Perceptron": {
        "Sex": False,  # p=1.7856e-01
        "cefr": True,  # p=3.6934e-36
        "academic_genre": True,   # p=4.8926e-05
        "language_env": True      # p=8.5035e-21
    },
    "PassiveAggressiveClassifier": {
        "Sex": True,   # p=1.2048e-03
        "cefr": True,  # p=1.5361e-02
        "academic_genre": False,  # p=3.2840e-01
        "language_env": False     # p=7.6755e-01
    },
    "MLPClassifier": {
        "Sex": True,   # p=4.4255e-04
        "cefr": True,  # p=8.1949e-17
        "academic_genre": True,   # p=2.9084e-04
        "language_env": True      # p=5.5349e-12
    },
    "LinearDiscriminantAnalysis": {
        "Sex": False,  # p=3.0043e-01
        "cefr": True,  # p=3.1519e-29
        "academic_genre": True,   # p=8.0842e-05
        "language_env": True      # p=4.8325e-19
    },
    "QuadraticDiscriminantAnalysis": {
        "Sex": True,   # p=2.7226e-07
        "cefr": True,  # p=1.7583e-31
        "academic_genre": True,   # p=1.2424e-27
        "language_env": True      # p=7.9565e-26
    },
    "BernoulliNB": {
        "Sex": True,   # p=2.0588e-05
        "cefr": True,  # p=5.1139e-75
        "academic_genre": True,   # p=2.6820e-14
        "language_env": True      # p=4.9281e-122
    },
    "GaussianNB": {
        "Sex": True,   # p=7.3276e-04
        "cefr": True,  # p=3.0021e-36
        "academic_genre": False,  # p=2.4545e-01
        "language_env": True      # p=1.5120e-18
    },
    "ExtraTreeClassifier": {
        "Sex": True,   # p=5.9765e-08
        "cefr": True,  # p=1.4190e-06
        "academic_genre": True,   # p=6.2747e-05
        "language_env": True      # p=2.3082e-07
    },
    "VotingClassifier": {
        "Sex": True,   # p=5.9649e-04
        "cefr": True,  # p=1.2214e-21
        "academic_genre": False,  # p=6.3496e-02
        "language_env": True      # p=1.2380e-27
    },
}

df = pd.DataFrame(significance).T  


df_numeric = df.astype(int)

features = df_numeric.columns  # ['Sex', 'cefr', 'academic_genre', 'language_env']

fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 12))

axes = axes.flatten()

for i, feat in enumerate(features):
    sub_df = df_numeric[[feat]]
    
    ax = axes[i]
    sns.heatmap(
        data=sub_df,
        annot=True,      
        cmap="YlGnBu",
        cbar=True,
        fmt="d",
        linewidths=0.5,
        vmin=0, vmax=1,  
        ax=ax
    )
    ax.set_title(f"Feature: {feat}")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.setp(ax.get_yticklabels(), rotation=0)

plt.tight_layout()
plt.show()
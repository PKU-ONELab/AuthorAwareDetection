features=("cefr" "Sex" "academic_genre" "language_env")

detector_names=(
    "LogisticRegression" 
    "XGBClassifier" 
    "SVC" 
    "LinearSVC" 
    "DecisionTreeClassifier" 
    "RandomForestClassifier" 
    "GradientBoostingClassifier" 
    "AdaBoostClassifier" 
    "BaggingClassifier" 
    "ExtraTreesClassifier" 
    "KNeighborsClassifier" 
    "NearestCentroid"  
    "RidgeClassifier" 
    "SGDClassifier"  
    "Perceptron" 
    "PassiveAggressiveClassifier"
    "MLPClassifier" 
    "LinearDiscriminantAnalysis" 
    "QuadraticDiscriminantAnalysis" 
    "MultinomialNB" 
    "BernoulliNB"  
    "GaussianNB" 
    "ComplementNB" 
    "ExtraTreeClassifier"  
    "VotingClassifier" 
    "StackingClassifier" 
    "NuSVC" 
)

base_path="./src/detectors/eval/evaluation_reports"

for feature in "${features[@]}"; do
    for detector in "${detector_names[@]}"; do
        #check if the file exists
        if [[ ! -f "${base_path}/${detector}_report.csv" ]]; then
            echo "File not found: ${base_path}/${detector}_report.csv"
            continue
        fi
        python hyp_test.py --input_csv "${base_path}/${detector}_report.csv" --feature $feature --alpha 0.05 --detector $detector
    done
done

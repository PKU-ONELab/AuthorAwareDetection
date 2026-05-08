

model_names=(
    "Qwen2.5-72B-Instruct"
    "llama3.1-70b-instruct"
    "Qwen2.5-32B-Instruct"
    "Qwen2.5-0.5B-Instruct"
    "Qwen2.5-1.5B-Instruct"
    "Qwen2.5-3B-Instruct"
    "Qwen2.5-7B-Instruct"
    "Qwen2.5-14B-Instruct"
    "llama3.1-8b-instruct"
    "llama3.2-1b-instruct"
    "llama3.2-3b-instruct"
    "Mistral-Small-Instruct-2409"
)


tasks=(
    "PTJ"
    "SMK"
)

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

base_dir=./src/detectors/eval/results






for detector in "${detector_names[@]}"; do
    for task in "${tasks[@]}"; do
        for model in "${model_names[@]}"; do

            python statcal.py \
                --input_csv "${base_dir}/${detector}/${model}_${task}.csv" \
                --model "${model}" \
                --output_jsonl "./src/detectors/eval/evaluation_reports/${detector}_report.jsonl"

        done      
    done
done 




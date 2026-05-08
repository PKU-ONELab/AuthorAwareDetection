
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




base_result_path="./src/detectors/simple_baseline/results"
out_dir_base_path="./src/detectors/eval/results"


for detector in "${detector_names[@]}"; do
    for task in "${tasks[@]}"; do
        for model in "${model_names[@]}"; do
            tmp_base_path="${base_result_path}/${detector}" 
            tmp_human_result_file_path="${tmp_base_path}/human_${task}_predictions.csv"
            tmp_ai_result_file_path="${tmp_base_path}/${model}_${task}_predictions.csv"
            
            tmp_out_dir="${out_dir_base_path}/${detector}"
            mkdir -p "${tmp_out_dir}"

            # skip if the output file already exists
            if [[ -f "${output_file_path}" ]]; then
                echo "Output file already exists: ${output_file_path}"
                continue
            fi


            python agg.py \
                --human_input_csv_path "${tmp_human_result_file_path}" \
                --ai_input_csv_path "${tmp_ai_result_file_path}" \
                --output_file_path "${tmp_out_dir}/${model}_${task}.csv"

        done      
    done
done 
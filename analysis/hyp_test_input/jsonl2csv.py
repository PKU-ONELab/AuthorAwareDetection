import pandas as pd

base_path='./src/detectors/eval/evaluation_reports'

detector_names=[
    "LogisticRegression" ,
    "XGBClassifier" ,
    "SVC" ,
    "LinearSVC" ,
    "DecisionTreeClassifier" ,
    "RandomForestClassifier" ,
    "GradientBoostingClassifier" ,
    "AdaBoostClassifier" ,
    "BaggingClassifier" ,
    "ExtraTreesClassifier" ,
    "KNeighborsClassifier" ,
    "NearestCentroid"  ,
    "RidgeClassifier" ,
    "SGDClassifier"  ,
    "Perceptron" ,
    "PassiveAggressiveClassifier",
    "MLPClassifier" ,
    "LinearDiscriminantAnalysis" ,
    "QuadraticDiscriminantAnalysis" ,
    "MultinomialNB" ,
    "BernoulliNB"  ,
    "GaussianNB" ,
    "ComplementNB", 
    "ExtraTreeClassifier"  ,
    "VotingClassifier" ,
    "StackingClassifier", 
    "NuSVC" ,
]


# read jsonl file
def read_jsonl_file(file_path):

    with open(file_path, 'r', encoding='utf-8') as f:
        data = f.readlines()
    for i in range(len(data)):
        data[i] = eval(data[i])
    return data


def reorganize_data(data):
    final_data=[]
    for i in range(len(data)):
        final_data.extend(data[i])
    return final_data

def filter_all_data(data):
    final_data=[]
    for i in range(len(data)):
        if 'all' in data[i].values() and 'Small' not in data[i].values():
            continue    
        final_data.append(data[i])
    return final_data


for detector_name in detector_names:
    try:
        data=read_jsonl_file(base_path+f'/{detector_name}_report.jsonl')
        final_data= reorganize_data(data)
        filtered_data=filter_all_data(final_data)
        df=pd.DataFrame(filtered_data)
        # save to csv
        df.to_csv(base_path+f'/{detector_name}_report.csv',index=False)
        print(f'{detector_name} saved successfully!')
    except:
        print(f'{detector_name} failed!') 
        continue 



    



# ?# Initialize data of lists
# data = [{'b': 2, 'c': 3}, {'a': 10, 'b': 20, 'c': 30}]

# Creates pandas DataFrame by passing
# Lists of dictionaries and row index.
# df = pd.DataFrame(data)

# print(df)





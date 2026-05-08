
import pandas as pd
import json

def load_csv_util(file_path):
    df = pd.read_csv(file_path)
    return df

def save_json_util(data,file_path):
    with open(file_path, 'w') as json_file:
        json.dump(data, json_file)
    print(f"Save json file to {file_path}.") 
    

def save_jsonl_append_util(data,file_path):
    with open(file_path, 'a') as json_file:
        json.dump(data, json_file)
        json_file.write('\n')
    print(f"Save jsonl file to {file_path}.")
    
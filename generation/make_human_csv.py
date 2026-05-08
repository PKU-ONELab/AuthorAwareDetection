import json
import os
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
base_feature_path = os.environ.get('AUTHOR_ROLE_DIR', str(REPO_ROOT / 'data' / 'author_roles'))

def get_feature_batch(human_code_batch,feature_code_dict):
    def get_feature_sample(human_code_sample):
        for key,values in feature_code_dict.items():
            if human_code_sample in values:
                return key
    feature_code_batch=[]
    for human_code_sample in human_code_batch:
        feature_code_batch.append(get_feature_sample(human_code_sample))
    return feature_code_batch

def load_json(file_path):
    with open(file_path, 'r') as f:
        data = json.load(f)
    return data

def mapping_country_to_language_enviroment_batch(country_code_batch):
    mappings = {
        "CHN":"EFL",
        "THA":"EFL",
        "JPN":"EFL",
        "KOR":"EFL",
        "IDN":"EFL",
        "PHL":"ESL",
        "PAK":"ESL",
        "SIN":"ESL",
        "TWN":"EFL",
        "ENS_USA":"NS",
        "HKG":"ESL",
        "ENS_GBR":"NS",
        "ENS_CAN":"NS",
        "ENS_AUS":"NS",
        "ENS_NZL":"NS"}
    language_env_batch=[]
    for country_code_sample in country_code_batch:
        language_env_batch.append(mappings[country_code_sample])
    return language_env_batch


def main():
    human_code_batch=load_json('data/processed/filtered_human_code.json')

    cefr_code=load_json(f'{base_feature_path}/cefr_code.json')
    country_code=load_json(f'{base_feature_path}/country_code.json')
    genre_code=load_json(f'{base_feature_path}/genre_code.json')
    sex_code=load_json(f'{base_feature_path}/sex_code.json')


    cefr_col_data = get_feature_batch(human_code_batch,cefr_code)
    country_col_data = get_feature_batch(human_code_batch,country_code)
    genre_col_data = get_feature_batch(human_code_batch,genre_code)
    sex_col_data = get_feature_batch(human_code_batch,sex_code)
    language_env_col = mapping_country_to_language_enviroment_batch(country_col_data)


    csv_data = {
        'human_code': human_code_batch,
        'cefr': cefr_col_data,
        'country': country_col_data,
        'sex': sex_col_data,
        'genre': genre_col_data,
        'language_env': language_env_col
    }


    df = pd.DataFrame(csv_data)
    df.to_csv('data/processed/human_with_feature.csv', index=False)
    print("CSV file created successfully!")




if __name__ == "__main__":
    main()

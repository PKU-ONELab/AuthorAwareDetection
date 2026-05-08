import os
import json

from prompt import get_filtered_human_code_batch



def get_filtered_human_code():
    # check if filtered_human_code.json exists
    filtered_code_path = 'data/processed/filtered_human_code.json'
    if not os.path.exists(filtered_code_path):
        os.makedirs(os.path.dirname(filtered_code_path), exist_ok=True)
        human_code = get_filtered_human_code_batch()

        with open(filtered_code_path, 'w') as f:
            json.dump(human_code,f)

    with open(filtered_code_path, 'r') as f:
        data=json.load(f)

    return data

def human_code_parser(human_code):
    human_feature_list = human_code.split('_')
    topic = human_feature_list[0]
    country = human_feature_list[1]
    if country == 'TWEN':
        country = 'TWN'
    number = human_feature_list[2]
    return topic, country, number



def human_code_to_text_sample(human_code,topic):
    base_human_source_file_path = os.environ.get("ICNALE_HUMAN_DIR", "data/raw_data/ICNALE_WE_2.6/WE_0_Unclassified_Unmerged")

    task_name,country,number = human_code_parser(human_code)

    levels=['B1_1','B1_2','A2_0','B2_0','XX_1','XX_2','XX_3']
    tmp_human_texts=[]
    for level in levels:
        file_name = f'{task_name}_{country}_{topic}0_{number}_{level}.txt'
        file_path = os.path.join(base_human_source_file_path,file_name)
        if os.path.exists(file_path):
            tmp_human_text = read_txt(file_path)
            tmp_human_texts.append(tmp_human_text)

    if len(tmp_human_texts)!=1:
        print(human_code)
        print(file_path)
        raise FileNotFoundError(f'Expected exactly one ICNALE file for {human_code}; last checked: {file_path}')
    return tmp_human_texts[0]

def human_code_to_text_batch(human_code_batch,topic):
    human_text_batch=[]
    for human_code in human_code_batch:
        human_text_batch.append(human_code_to_text_sample(human_code,topic))
    return human_text_batch


def read_txt(file_name):
    with open(file_name, 'r') as f:
        content = f.read()
    return content




def format_data(human_text_batch):
    final_data=[]
    for human_text in human_text_batch:
        final_data.append([human_text])
    return final_data


def save_human_texts(human_code_data,topic,output_path):
    save_file_name = f'human_{topic}.json'
    save_file_path = os.path.join(output_path, save_file_name)
    human_data = human_code_to_text_batch(human_code_batch=human_code_data,topic=topic)
    human_data_formatted = format_data(human_data)
    with open(save_file_path,'w') as f:
        json.dump(human_data_formatted,f)
        print(f'Save file to {save_file_path}')
    return human_data_formatted



def main():
    output_path='data/human'
    os.makedirs(output_path, exist_ok=True)
    human_code_data = get_filtered_human_code()
    topics=['PTJ','SMK']
    for topic in topics:
        save_human_texts(human_code_data,topic,output_path)



if __name__ == "__main__":
    main()

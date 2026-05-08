import re 
import string
import copy
import json
import pickle 
import os
import sys
import toml
from typing import List


# Text utils

def normalize_text(s):
    """Lower text and remove punctuation, articles and extra whitespace."""
    def remove_articles(text):
        return re.sub(r'\b(a|an|the)\b', ' ', text)

    def white_space_fix(text):
        return ' '.join(text.split())

    def remove_punc(text):
        exclude = set(string.punctuation)
        return ''.join(ch for ch in text if ch not in exclude)

    def lower(text):
        return text.lower()

    return white_space_fix(remove_articles(remove_punc(lower(s.strip()))))







def normalize_output(output_text:str) -> str:
   """
    Remove the special tokens etc for query breaking 
    Args: 
        output_text: the llm output string 
    Return:
        normalized_output: the normalized output string
   """
   normalized_output = output_text.replace("<|start_header_id|>assistant<|end_header_id|>","")
   #strip the \n
   normalized_output = normalized_output.strip()
   #remove the "*"
   normalized_output = normalized_output.replace('*', '')
   #if the last of the output is '.', remove"."
   if normalized_output.endswith("."):
      normalized_output = normalized_output[:-1]
   return normalized_output



# data loading utils
class DataUtils:
    @staticmethod
    def load_queries(data) -> list:
        """
        Load query in a batch,list 
        """
        query_batch = [] 
        for item in data:
            query = item['question']
            query_batch.append(query)
        return query_batch

    @staticmethod
    def load_answers(data) -> list:
        answer_batch=[]
        for item in data:
            try:
                answer_list = item['answer']
            except:
                answer_list = item['answers']
            answer_batch.append(answer_list)
        return answer_batch
    
    @staticmethod
    def load_contexts(data) -> list:
        if isinstance(data[0],dict):
            context_batch = []
            for item in data:
                context_item= item['ctxs']
                tmp_context_list = []
                for context_entry in context_item:
                    tmp_context_list.append(context_entry['text'])
                context_batch.append(tmp_context_list)
            return context_batch
        if isinstance(data[0],list):
            return data
        


# IO utils 

def load_variables(toml_file_path):
    try:
        with open(toml_file_path, 'r') as file:
            data = toml.load(file)
    except FileNotFoundError:
        print(f"File not found: {toml_file_path}", file=sys.stderr)
        return
    except toml.TomlDecodeError:
        print(f"Error decoding TOML file: {toml_file_path}", file=sys.stderr)
        return
    # Set environment variables
    for key, value in data.items():
        os.environ[key] = str(value)




class FileIOHelper:
    @staticmethod
    def data_reformulation(data:dict,
                           context_batch:list):
        data_reformulated = copy.deepcopy(data)
        for i in range(len(data_reformulated)):
            tmp_ctx_list = []
            sent_list = context_batch[i]
            assert isinstance(sent_list,list)
            for ctx_item in sent_list:
                assert isinstance(ctx_item,str)
                tmp_ctx_list.append({'text':ctx_item})       
            data_reformulated[i]['ctxs'] = tmp_ctx_list
        return data_reformulated

    @staticmethod
    def dump_jsonl(save_lst,path,encoding='utf-8'):
        with open(path,'w',encoding=encoding) as f:
            for item in save_lst:
                f.write(json.dumps(item)+'\n')


    @staticmethod
    def dump_json(obj, file_path, encoding="utf-8"):
        if not os.path.exists(os.path.dirname(file_path)):
            os.makedirs(os.path.dirname(file_path))
        with open(file_path, 'w', encoding=encoding) as fw:
            json.dump(obj, fw)


    @staticmethod
    def load_json(file_name, encoding="utf-8"):
        with open(file_name, 'r', encoding=encoding) as fr:
            return json.load(fr)

    @staticmethod
    def write_str(s, path):
        with open(path, 'w') as f:
            f.write(s)

    @staticmethod
    def load_str(path):
        with open(path, 'r') as f:
            return '\n'.join(f.readlines())

    @staticmethod
    def dump_pickle(obj, path):
        if not os.path.exists(os.path.dirname(path)):
            os.makedirs(os.path.dirname(path))
        with open(path, 'wb') as f:
            pickle.dump(obj, f)

    @staticmethod
    def load_pickle(path):
        with open(path, 'rb') as f:
            return pickle.load(f)
        

def makeStringRed(message):
    return f"\033[91m {message}\033[00m"









def decode_file_name(file_name_str):
    """
    Example file name:
        {dataset_name}_{model_name}_{shot_number}_{setting}_{test_num}.json

    """
    
    file_name_str = file_name_str.replace(".json","")
    file_name_parts = file_name_str.split("_")
    dataset_name = file_name_parts[0]
    model_name = file_name_parts[1]
    shot_number = file_name_parts[2]
    setting = file_name_parts[3]
    test_num = file_name_parts[4]

    settings_dict = {
        "dataset_name":dataset_name,
        "model_name":model_name,
        "setting":setting,
        "shot_number":shot_number,
        "test_num":test_num
    }

    return settings_dict







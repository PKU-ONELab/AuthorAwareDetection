"""
Get the data aggregated by features
"""

import json
import os 
import shutil


def code_parser(code_name):
    """
    Example Input:
        WE_CHN_044
    
    Example Output:
        CHN, 044
    """
    code_list = code_name.split("_")
    country,person_num = code_list[1],code_list[2]
    return country,person_num

def get_dir_all_filename(dir_path):
    file_names = []
    # Walk through the directory and get file names
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_names.append(os.path.join(root, file))
    return file_names

def file_name_filter(file_name,country,person_num):
    # judge if the file name contain country and person_num
    return (country in file_name and person_num in file_name)



def content_fetcher(country,person_num):
    """
    Given the code, find the target file name.
    """    
    
    def get_file_name(file_path):
        return file_path.split('/')[-1]
    
    file_names = get_dir_all_filename(raw_data_path)    
    
    tmp_file_names=[]
    
    for file_name in file_names:
        if file_name_filter(file_name,country,person_num):        
            tmp_file_names.append(get_file_name(file_name))
    
    return tmp_file_names




def dict_to_files(dic,base_path):
    """
    According to dict to find files and save files
    """
    for key,values in dic.items():
        target_base_path= f"{base_path}/{key}"
        os.makedirs(target_base_path,exist_ok=True)
        # copy the file from raw dir to the target path 
        
        for value in values:
            country_num,person_num = code_parser(value)
            tmp_file_names = content_fetcher(country_num,person_num)
            

            for tmp_file_name in tmp_file_names:    
                source_file_path = raw_data_path + '/' + tmp_file_name  
                target_path = target_base_path + '/' + tmp_file_name                
                # copy the source_file_path file to target_path
                shutil.copyfile(source_file_path, target_path)
    

        
def main():
    with open('cefr_code.json','r') as f:
        cerf_code = json.load(f)

    with open('genre_code.json','r') as f:
        genre_code = json.load(f)   

    with open('sex_code.json','r') as f:
        sex_code = json.load(f)
        
    dict_to_files(cerf_code,cerf_path)
    dict_to_files(genre_code,genre_path)
    dict_to_files(sex_code,sex_path)




if __name__ == '__main__':
    raw_data_path = "data/raw_data"
    cerf_path = "data/processed_data/cefr"
    genre_path = "data/processed_data/genre"
    sex_path = "data/processed_data/sex"
    main()






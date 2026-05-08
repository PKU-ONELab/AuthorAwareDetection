import logging
import json
import pandas as pd


class TextClassificationDataset:
    def __init__(self, file_path):
        logging.info("Initializing dataset loading.")
        self.data_human = []
        self.data_ai = []
        self.load_data(file_path)

    def load_data(self, file_path):
        logging.info("Loading data from %s", file_path)

        with open(file_path, 'r') as f:
            for line in f:
                tmp_sample = json.loads(line)
                tmp_question = tmp_sample['question'] 
                tmp_human_answer_list = tmp_sample['human_answers']
                tmp_ai_answer_list = tmp_sample['chatgpt_answers']
                for tmp_human_answer in tmp_human_answer_list:
                    for tmp_ai_answer in tmp_ai_answer_list:
                        human_sample = {
                            'text': tmp_human_answer,
                            'question': tmp_question 
                        }
                        ai_sample = {
                            'text': tmp_ai_answer,
                            'question':tmp_question
                        }
                        self.data_human.append(human_sample)
                        self.data_ai.append(ai_sample)


    def create_dataframe(self):
        logging.info("Creating combined DataFrame from human and AI data.")
        df_human = pd.DataFrame(self.data_human)
        df_ai = pd.DataFrame(self.data_ai)
        

        df_human['label'] = 1  # Human-written
        df_ai['label'] = 0     # AI-generated

        df = pd.concat([df_human, df_ai], ignore_index=True)
        logging.info("DataFrame created successfully with %d rows.", len(df))
        return df



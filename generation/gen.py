import json 
from argparse import ArgumentParser
from lm import VLLMModel
from prompt import get_sys_prompt_batch,task_prompt_PTJ,task_prompt_SMK


class AI_Text_Generator:
    def __init__(self,args):
        self.args = args
        self.MODEL_NAME =  args.model_name 
        self.llm=VLLMModel(model_name = self.MODEL_NAME,temperature=0.95)

    def generate_docs(self,task_prompt):
        """
        input: questions: list of questions
        Generate a list of documents
        """
        sys_prompt_batch = get_sys_prompt_batch()
        
        tmp_dialogs=[]
        for system_prompt in sys_prompt_batch:
            tmp_dialog = [{"role":"system","content":system_prompt},{"role": "user", "content":task_prompt}]
            tmp_dialogs.append(tmp_dialog) 
        
        outputs = self.llm.generate(chat_list_batch=tmp_dialogs,temperature=0.95)
        
        docs=[]
        for output_sample in outputs:
            sample_docs=[]
            for sample_docs_batch in output_sample.outputs:
                sample_docs.append(sample_docs_batch.text)
            docs.append(sample_docs)
        
        with open(self.args.output_path, 'w') as f:
            json.dump(docs, f)
        return docs 
    
    def run(self):
        if self.args.task_name == "PTJ":
            self.generate_docs(task_prompt=task_prompt_PTJ)
        elif self.args.task_name == "SMK":
            self.generate_docs(task_prompt=task_prompt_SMK)



if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--output_path', type=str, required=True, help='The path to the output data')
    parser.add_argument('--model_name', type=str, required=True, help='The model name')
    parser.add_argument('--task_name',type=str,required=True,help='The name of the task',choices=['PTJ','SMK'])
    args = parser.parse_args()
    generator = AI_Text_Generator(args)
    generator.run()

    
 
    









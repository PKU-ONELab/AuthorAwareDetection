import os
from vllm import LLM,SamplingParams
from transformers import AutoTokenizer

class VLLMModel:
    def __init__(self,
                 model_name:str,
                 tensor_parallel_size=1,
                 gpu_memory_utilizaton:float=0.9,
                 temperature:float = 0,
                 max_tokens:int = 8192
                 ):
        
        model_path_mapping = {
            'Qwen2.5-0.5B-Instruct':'Qwen/Qwen2.5-0.5B-Instruct',  
            'Qwen2.5-1.5B-Instruct':'Qwen/Qwen2.5-1.5B-Instruct',  
            'Qwen2.5-3B-Instruct':'Qwen/Qwen2.5-3B-Instruct',  
            'Qwen2.5-7B-Instruct':'Qwen/Qwen2.5-7B-Instruct', 
            'Qwen2.5-14B-Instruct':'Qwen/Qwen2.5-14B-Instruct',
            'Qwen2.5-32B-Instruct':'Qwen/Qwen2.5-32B-Instruct',
            'Qwen2.5-72B-Instruct':'Qwen/Qwen2.5-72B-Instruct',
            'llama3-8b-instruct':'meta-llama/Meta-Llama-3-8B-Instruct' ,
            'llama3.1-8b-instruct' : 'meta-llama/Llama-3.1-8B-Instruct',
            'llama3.1-70b-instruct' : 'meta-llama/Llama-3.1-70B-Instruct',
            'llama3-70b-instruct':'meta-llama/Meta-Llama-3-70B-Instruct',
            'llama3.2-1b-instruct' : 'meta-llama/Llama-3.2-1B-Instruct',
            'llama3.2-3b-instruct' : 'meta-llama/Llama-3.2-3B-Instruct',
            'Phi-3.5-mini-instruct': 'microsoft/Phi-3.5-mini-instruct',
            'Mistral-Small-Instruct-2409':'mistralai/Mistral-Small-Instruct-2409',
            'gpt2-xl':'openai-community/gpt2-xl',
            'llama2-13b-chat':'meta-llama/Llama-2-13b-chat-hf',
            'llama2-7b-chat':'meta-llama/Llama-2-7b-chat-hf',
            'mistral-7b-instruct':'mistralai/Mistral-7B-Instruct-v0.1',    
        }
        
        self.model_name = model_name
        self.model_path = os.environ.get(f"MODEL_PATH_{model_name}", model_path_mapping[model_name])

        # model running setting
        self.tensor_parallel_size = tensor_parallel_size
        self.gpu_memory_utilization = gpu_memory_utilizaton
        if model_name == 'gpt2-xl':
            self.max_model_len = 1024
        else:
            self.max_model_len = 1024

        
        # model sampling params 
        self.temperature = temperature
        self.max_tokens = max_tokens

        if model_name in ['llama3.1-8b-instruct','Qwen2.5-3B-Instruct','Qwen2.5-7B-Instruct']:
            self.tensor_parallel_size = 1 
        elif model_name == 'Qwen2.5-14B-Instruct' or model_name == 'llama2-13b-chat':
            self.tensor_parallel_size = 1
        elif model_name == 'Qwen2.5-32B-Instruct':
            self.tensor_parallel_size = 4
        elif model_name in ['Qwen2.5-72B-Instruct','llama3.1-70b-instruct','Mistral-Small-Instruct-2409','Phi-3.5-mini-instruct'] :
            self.tensor_parallel_size = 4
        else:
           self.tensor_parallel_size = 1

        self.llm = LLM(model=self.model_path,
                swap_space=24,
                tensor_parallel_size=self.tensor_parallel_size,
                gpu_memory_utilization=self.gpu_memory_utilization,
                max_model_len= self.max_model_len
                 )
        
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_path)

        self.llm.set_tokenizer(self.tokenizer)
        

        
    def get_input(self,
                  chat_list_batch:list):
        """
        Format each chat_list in chat_list_batch to correct formatted string.
        Args:
            chat_list_batch: list of list, each chat list item is a item to be formatted
        Return:
            formatted_chat_list_batch: list of strings 
        """
        chat_list_batch_apply=self.tokenizer.apply_chat_template(chat_list_batch,tokenize=False,add_generation_prompt=True)
        return chat_list_batch_apply

    

    

    def generate(self,
                 chat_list_batch:list,
                 temperature=None, 
                 n=1
                 ):
        
        input_token_strings_list = self.get_input(chat_list_batch)
        
        if temperature == None:
            temperature = self.temperature
        
        sampling_params = SamplingParams(temperature=temperature,max_tokens=self.max_tokens,n=n)
        outputs = self.llm.generate(input_token_strings_list,sampling_params=sampling_params)

        return outputs






    













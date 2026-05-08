"""
Original prompt for the learner
"""
import json
import os
import logging
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROLE_DIR = REPO_ROOT / "data" / "author_roles"
DEFAULT_PROMPT_FILE = Path(__file__).resolve().parent / "prompts" / "author_role_prompts.jsonl"

task_prompt_PTJ = """Do you agree or disagree with the following statements? Use reasons and specific details to support your opinion.
(Topic) It is important for college students to have a part-time job.

Instructions
1. Clarify your opinions and show the reasons and some examples.
2. You must use MS Word or a similar word processor.
3. The length of your single essay should be from 200 to 300 WORDS (not letters). Too short or too long essays cannot be accepted. You can check the length of your essay using the word count function of MS Word.
4. You must run spell check before completing your writing.
"""

task_prompt_SMK = """Do you agree or disagree with the following statements? Use reasons and specific details to support your opinion.
(Topic) Smoking should be completely banned at all the restaurants in the country.

Instructions
1. Clarify your opinions and show the reasons and some examples.
2. You must use MS Word or a similar word processor.
3. The length of your single essay should be from 200 to 300 WORDS (not letters). Too short or too long essays cannot be accepted. You can check the length of your essay using the word count function of MS Word.
4. You must run spell check before completing your writing.
"""






class CodeConverter:
    def __init__(self, base_path):
        """
        Initialize the CodeConverter with a base directory containing the JSON files.

        Args:
            base_path (str): The directory where the JSON files are stored.
        """
        self.base_path = base_path
        self.person_data = None
        self.cefr_code = None
        self.genre_code = None
        self.sex_code = None
        self.country_code = None
        self.init_reference_data()
        self.init_person_data()

    @staticmethod
    def load_json(file_path):
        """
        Load a JSON file and return its content.

        Args:
            file_path (str): The full path to the JSON file.

        Returns:
            dict or list: The parsed JSON content.
        """
        if not os.path.exists(file_path):
            logging.error("JSON file not found: %s", file_path)
            return None
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            logging.error("Error loading JSON file %s: %s", file_path, str(e))
            return None

    def init_person_data(self):
        """
        Initialize person_data from the 'person_code.json' file.
        """
        file_path = os.path.join(self.base_path, 'person_code.json')
        self.person_data = self.load_json(file_path)
        if self.person_data is None:
            logging.warning("person_data is None. Check 'person_code.json' file.")

    def init_reference_data(self):
        """
        Initialize the reference dictionaries (cefr_code, genre_code, sex_code, country_code)
        from their respective JSON files.
        """
        self.cefr_code = self.load_json(os.path.join(self.base_path, 'cefr_code.json'))
        self.genre_code = self.load_json(os.path.join(self.base_path, 'genre_code.json'))
        self.sex_code = self.load_json(os.path.join(self.base_path, 'sex_code.json'))
        self.country_code = self.load_json(os.path.join(self.base_path, 'country_code.json'))

        if any(dic is None for dic in [self.cefr_code, self.genre_code, self.sex_code, self.country_code]):
            logging.warning("One or more reference data files are not loaded properly.")

    def get_feature_from_dict(self, feature_dict, sample_code):
        """
        Given a feature dictionary (mapping from feature value to a list of sample codes),
        and a sample code, return the corresponding feature value.

        Args:
            feature_dict (dict): A dictionary mapping feature values to lists of sample codes.
            sample_code (str): The code for which we want to find the feature value.

        Returns:
            str: The feature value corresponding to the given sample_code.
                 Returns None if the sample_code is not found in the dictionary.
        """
        for key, values in feature_dict.items():
            if sample_code in values:
                return key
        logging.debug("Sample code %s not found in the given feature dictionary.", sample_code)
        return None

    def main(self):
        """
        Construct a list of feature combinations for each person sample found in person_data.

        Returns:
            list: A list of feature arrays [CEFR_value, Sex_value, Country_value, Genre_value].
        """
        if self.person_data is None:
            logging.error("person_data is not initialized. Cannot proceed.")
            return []

        batch_features = []
        for person_sample in self.person_data:
            tmp_cefr = self.get_feature_from_dict(self.cefr_code, person_sample)
            tmp_sex = self.get_feature_from_dict(self.sex_code, person_sample)
            tmp_country = self.get_feature_from_dict(self.country_code, person_sample)
            tmp_genre = self.get_feature_from_dict(self.genre_code, person_sample)

            # Only append if all features are found, else log a warning
            if None in [tmp_cefr, tmp_sex, tmp_country, tmp_genre]:
                logging.warning("Missing one or more feature values for sample %s", person_sample)
            else:
                batch_features.append([tmp_sex,tmp_genre,tmp_cefr,tmp_country])

        return batch_features

    def main_filter_codes(self):

        if self.person_data is None:
            logging.error("person_data is not initialized. Cannot proceed.")
            return []

        filtered_codes = []
        for person_sample in self.person_data:
            tmp_cefr = self.get_feature_from_dict(self.cefr_code, person_sample)
            tmp_sex = self.get_feature_from_dict(self.sex_code, person_sample)
            tmp_country = self.get_feature_from_dict(self.country_code, person_sample)
            tmp_genre = self.get_feature_from_dict(self.genre_code, person_sample)

            # Only append if all features are found, else log a warning
            if None in [tmp_cefr, tmp_sex, tmp_country, tmp_genre]:
                logging.warning("Missing one or more feature values for sample %s", person_sample)
            else:
                filtered_codes.append(person_sample)

        return filtered_codes




class PromptLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.sex_map = {}
        self.acad_map = {}
        self.cefr_map = {}
        self.country_map = {}
        self._load_prompts()

    def _load_prompts(self):
        # Read the JSONL file line by line
        with open(self.file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                data = json.loads(line)
                field = data.get("field")
                value = data.get("value")
                prompt = data.get("prompt")

                if field == "Sex":
                    self.sex_map[value] = prompt
                elif field == "Acad. Genre":
                    self.acad_map[value] = prompt
                elif field == "CEFR":
                    self.cefr_map[value] = prompt
                elif field == "Country":
                    self.country_map[value] = prompt

    def get_sex_prompt(self, value):
        return self.sex_map.get(value, "")

    def get_acad_prompt(self, value):
        return self.acad_map.get(value, "")

    def get_cefr_prompt(self, value):
        return self.cefr_map.get(value, "")

    def get_country_prompt(self, value):
        return self.country_map.get(value, "")





class PromptGenerator:
    def __init__(self, prompt_loader):
        self.prompt_loader = prompt_loader

    def get_prompt(self, sex_value, acad_value, cefr_value, country_value):
        # Retrieve corresponding prompt lines
        sex_prompt = self.prompt_loader.get_sex_prompt(sex_value)
        acad_prompt = self.prompt_loader.get_acad_prompt(acad_value)
        cefr_prompt = self.prompt_loader.get_cefr_prompt(cefr_value)
        country_prompt = self.prompt_loader.get_country_prompt(country_value)

        # Combine the individual prompts into one coherent prompt
        prompt = " ".join(filter(None, [sex_prompt, acad_prompt, cefr_prompt, country_prompt]))
        return prompt



def get_sys_prompt_batch():
    loader = PromptLoader(os.environ.get('AUTHOR_ROLE_PROMPTS', str(DEFAULT_PROMPT_FILE)))
    generator = PromptGenerator(loader)
    logging.basicConfig(level=logging.INFO)
    converter = CodeConverter(os.environ.get('AUTHOR_ROLE_DIR', str(DEFAULT_ROLE_DIR)))
    batch_features = converter.main()
    sys_prompt_batch=[]
    for sample_feature in batch_features:
        sys_prompt_text=generator.get_prompt(sample_feature[0],sample_feature[1],sample_feature[2],sample_feature[3])
        sys_prompt_batch.append(sys_prompt_text)
    return sys_prompt_batch


def get_filtered_human_code_batch():
    converter = CodeConverter(os.environ.get('AUTHOR_ROLE_DIR', str(DEFAULT_ROLE_DIR)))
    batch_human_code = converter.main_filter_codes()
    return batch_human_code

if __name__ == "__main__":
    get_sys_prompt_batch()

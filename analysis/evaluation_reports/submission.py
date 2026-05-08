import os
import json

def get_jsonl_filenames_in_current_dir() -> list[str]:
    """
    Returns a list of all .jsonl filenames in the current directory.
    """
    jsonl_filenames = []
    for filename in os.listdir():
        if filename.endswith(".jsonl"):
            jsonl_filenames.append(filename)
    return jsonl_filenames

def parse_jsonl_file(filename: str) -> list[dict]:
    """
    Opens a .jsonl file and returns a list of dicts
    (each line is one JSON object).
    """
    data_list = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            data = json.loads(line.strip())
            data_list.extend(data)
    return data_list

def organize_data(scores, detector_name):
    data = {'scores': scores, 'detector_name': detector_name}
    return data

if __name__ == "__main__":
    submission = []
    jsonl_file_names = get_jsonl_filenames_in_current_dir()
    for jsonl_file_name in jsonl_file_names:
        detector_name = jsonl_file_name.replace('_report.jsonl','')
        score_list = parse_jsonl_file(jsonl_file_name)
        final_data = organize_data(score_list, detector_name)
        submission.append(final_data)
    assert isinstance(submission[0]['scores'][0],dict)

    
    with open('submission.json', 'w', encoding='utf-8') as f:
        json.dump(submission, f, indent=4)  # Use indent=4 for pretty-print
        print("Save successful!")
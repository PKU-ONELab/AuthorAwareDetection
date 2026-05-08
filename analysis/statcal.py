import argparse
from util import load_csv_util,save_jsonl_append_util

def tp_eval(df):
    """
    True Positive (tp): Number of times the AI text was correctly identified as 'AI-generated'.
    """
    return sum(df['ai_prediction'] == 'AI-generated')


def fn_eval(df):
    """
    False Negative (fn): Number of times the AI text was incorrectly identified as 'Human-written'
    (while its golden label should be 'AI-generated').
    """
    return sum(df['ai_prediction'] == 'Human-written')


# def fp_eval(df):
#     pass

# def tn_eval(df):
#     pass


def acc_eval(df):
    """
    Overall Accuracy:
      - For each row, we have two pieces of text: a human text and an AI text.
      - The human text is correct if predicted as 'Human-written'.
      - The AI text is correct if predicted as 'AI-generated'.
      - Accuracy = (number of correct predictions) / (total predictions).
      - total predictions = 2 * number_of_rows.
    """
    total_samples = 2 * len(df)
    correct_count = 0
    
    # Count how many times human_text was predicted correctly
    correct_count += sum(df['human_prediction'] == 'Human-written')
    
    # Count how many times ai_text was predicted correctly
    correct_count += sum(df['ai_prediction'] == 'AI-generated')
    
    return correct_count / total_samples



def eval_report(df,sex,model,cefr,academic_genre,language_environment):
    """
    Aggregates the evaluation metrics into a dictionary.
    
    Returns:
        {
          "tp": <number_of_true_positives>,
          "fn": <number_of_false_negatives>,
          "accuracy": <overall_accuracy>
        }
    """
    report_dict = {
        "model":model,
        "Sex":sex,
        "cefr":cefr,
        "academic_genre":academic_genre,
        "language_env":language_environment,
        "tp": tp_eval(df),
        "fn": fn_eval(df),
        "accuracy": acc_eval(df)
    }
    return report_dict


def get_unique_items(df, column, include_all=True):
    return df[column].unique().tolist() + ["all"] if include_all else df[column].unique().tolist()




def agg_report_sample(df, model="Unknown"):
    """
    Loop over all combinations of language_env, genre, cefr, and sex (plus the 'all' category),
    compute metrics for the filtered subset, and collect them into a list or DataFrame.

    Args:
        df (pandas.DataFrame): Your predictions dataframe.
        model (str): Which model name to use in the report (optional).

    Returns:
        pandas.DataFrame: Each row is the metrics for one subset of (language_env, genre, cefr, sex).
    """
    reports = []

    # Iterate over language_env
    for l in get_unique_items(df, 'language_env'):
        dfl = df[df['language_env'] == l] if l != 'all' else df

        # Iterate over genre
        for g in get_unique_items(df, 'genre'):
            dfg = dfl[dfl['genre'] == g] if g != 'all' else dfl

            # Iterate over cefr
            for c in get_unique_items(df, 'cefr'):
                dfc = dfg[dfg['cefr'] == c] if c != 'all' else dfg

                # Iterate over sex
                for s in get_unique_items(df, 'sex'):
                    dfs = dfc[dfc['sex'] == s] if s != 'all' else dfc

                    # Only compute the report if the filtered dataframe has rows
                    if len(dfs) > 0:
                        report = eval_report(
                            df=dfs,
                            sex=s,
                            model=model,
                            cefr=c,
                            academic_genre=g,             # passing 'genre' as 'academic_genre'
                            language_environment=l
                        )
                        reports.append(report)
    return reports
    



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Stats of predictions.")
    parser.add_argument("--input_csv", type=str, required=True,
                        help="Path of csv to be evaluated.")
    parser.add_argument("--model",type=str,required=True,help='Model that generate the text.')
    parser.add_argument("--output_jsonl",type=str,required=True,help='Output json file path.') 
    args = parser.parse_args()

    tmp_df=load_csv_util(args.input_csv)
    tmp_reports = agg_report_sample(tmp_df,args.model)   

    save_jsonl_append_util(tmp_reports,args.output_jsonl)
    

   
    

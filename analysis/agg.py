
import pandas as pd 
import argparse
from util import load_csv_util


def agg(human_text_pred_df_path,ai_text_pred_df_path,persona_df_path,out_file_path):
    """
    The columns of human_text_pred_df and ai_text_pred_df are ['text','prediction']
    """
    # rename the human_text_pred_df to 'human_text' 'human_prediction'
    # rename the ai_text_pred_df to 'ai_text' 'ai_prediction'    
    flist = []
    human_text_pred_df=load_csv_util(human_text_pred_df_path) 
    ai_text_pred_df = load_csv_util(ai_text_pred_df_path)
    persona_df=load_csv_util(persona_df_path)
    human_text_pred_df_final = human_text_pred_df.rename(columns = {'text' :'human_text', 'prediction':'human_prediction'})
    ai_text_pred_df_final = ai_text_pred_df.rename(columns = {'text' :'ai_text', 'prediction':'ai_prediction'})
    flist.append(persona_df)
    flist.append(human_text_pred_df_final)
    flist.append(ai_text_pred_df_final)
    df_out = pd.concat(flist,axis=1,ignore_index=False) 
    df_out.to_csv(out_file_path)
    print(f"Save csv file to {out_file_path}.") 



def main():
    parser = argparse.ArgumentParser(description="Aggregate the different files.")
    parser.add_argument("--human_input_csv_path", type=str, required=True,
                        help="Path to the Human CSV file containing 'text' and 'prediction' columns.")
    parser.add_argument("--ai_input_csv_path", type=str, required=True,
                        help="Path to the AI CSV file containing 'text' and 'prediction' columns.")
    parser.add_argument("--output_file_path",type=str,required=True,help="The output file path of the concated file.")
    
    args = parser.parse_args()

    persona_df_path='data/processed/human_with_feature.csv'
    
    agg(human_text_pred_df_path=args.human_input_csv_path,ai_text_pred_df_path=args.ai_input_csv_path,persona_df_path=persona_df_path,out_file_path=args.output_file_path)


if __name__ == "__main__":
    main()





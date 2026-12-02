from data_loader import DataLoader
from data_loader import pd
from data_profiler import DataProfiler
from model_development_comparision import ModelComparision
from preprocessing import PreProcessor
from eda import EDA
from feature_engineering import FeatureEngineering
from utils.model_saver import Model_Saver
from utils.config import RAW_DATA_DIR, OUTPUT_DIR, PROCESSED_DATA_DIR
from gamesuccessinference import GameSuccessInference
import argparse
import json

XGB_COMM = None
XGB_CRIT = None
RF_COMM = None
RF_CRIT = None

def eda(df: pd.DataFrame):
    eda = EDA(df)
    eda.analyse_numeric_overview()
    eda.analyse_categorical_data()
    eda.analyse_missing_data()
    eda.analyse_duplicate_data()
    eda.analyse_target_variables()
    eda.correlation_matrix(str(OUTPUT_DIR))
    eda.business_observations_visualizations(str(OUTPUT_DIR))


def preprocessing(df: pd.DataFrame):
    preprocessing = PreProcessor(df, OUTPUT_DIR / 'reports/preprocessing_report.md')
    preprocessing.reporting_prediction_targets()
    preprocessing.feature_audit()
    preprocessing.report_invalid_data()
    preprocessing.save_final_dataset(PROCESSED_DATA_DIR / 'steam_games_cleaned.csv')


def feature_engineering():
    feature_eng = FeatureEngineering(PROCESSED_DATA_DIR / 'steam_games_cleaned.csv', OUTPUT_DIR / 'reports/feature_engineering_report.md')
    feature_eng.bin_prices()
    feature_eng.parse_date()
    feature_eng.parse_avg_owners()
    feature_eng.calculate_review_score()
    feature_eng.count_literals_per_row(['genres', 'tags', 'categories', 'supported_languages'])

    feature_eng.correlation_matrix(column_names=['release_month', 'price',
                                                 'avg_owners', 'genres_count', 
                                                 'categories_count', 'tags_count', 
                                                 'review_score', 'supported_languages_count']
                                                 , path=OUTPUT_DIR / 'figures/feature_eng_corr_matrix.png')

    feature_eng.encode_column(['genres', 'categories'])
    feature_eng.encode_column(['tags'], threshold=500)

    feature_eng.drop_columns(['positive', 'negative',
                              'tags_count', 'categories_count', 'genres_count',
                               'release_year', 'supported_languages'])

    feature_eng.feature_importance(path=PROCESSED_DATA_DIR / 'features.csv')


def xgb_model_investigation(model_compare: ModelComparision):
    model_compare.feature_scoring_xgb()
    global XGB_COMM, XGB_CRIT, RF_COMM, RF_CRIT
    XGB_COMM, XGB_CRIT, RF_COMM, RF_CRIT = model_compare.build_models()


def build_rf_xgb(model_compare: ModelComparision, model_save: Model_Saver):
    global XGB_COMM, XGB_CRIT, RF_COMM, RF_CRIT
    model_save.save_models(XGB_COMM, XGB_CRIT,
                            OUTPUT_DIR/'models/commercial_model.joblib',
                            OUTPUT_DIR/'models/critical_model.joblib')


def train_model():
    data_loader = DataLoader(RAW_DATA_DIR / 'steam_games.csv')
    df = data_loader.load()
    
    # data_profiler = DataProfiler()
    # data_profiler.profile(df)
    
# #EDA with visualization and EDA report.
    #eda(df)
    
#Preprocessing
   # preprocessing(df)
    
#Feature Engineering
    feature_engineering()
    
#XGB Model Investigation
    model_compare = ModelComparision(PROCESSED_DATA_DIR / 'features.csv', report_path=OUTPUT_DIR / 'reports/xgb_model_investigation.md')
    xgb_model_investigation(model_compare)

#Buildin & Comparing XGB and RF Models
    model_save = Model_Saver()
    build_rf_xgb(model_compare, model_save)

def predict_new_game(input_path):
    inference = GameSuccessInference()

    game_dict = dict()
    with open(input_path, 'r') as file:
        game_dict = json.load(file)
        
    prediction = inference.predict(game_dict)
    print(f'Commercial Success: {prediction['commercial']}')
    print(f'Critical Success: {prediction['critical']}')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-m', '--mode', type=str, help='\'train\' to run through the entire model training, ' \
    '\'predict\' to predict a new game\'s success fed through a json via --input')
    parser.add_argument('-i', '--input', type=str, help='new game\'s details json path')

    args = parser.parse_args()

    if args.mode == 'train':
        train_model()
    elif args.mode == 'predict':
        predict_new_game(args.input)
    
    

if __name__ == '__main__':
    main()
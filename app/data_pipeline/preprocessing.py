import pandas as pd


class DataPreprocessor:

    @staticmethod
    def clean_data(df):
        """
        Basic cleaning
        """

        # Remove missing values
        df = df.dropna()

        # Remove duplicate rows
        df = df.drop_duplicates()

        return df

    @staticmethod
    def add_returns(df):

        df["Daily_Return"] = df["Close"].pct_change()

        return df
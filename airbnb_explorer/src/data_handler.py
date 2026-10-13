import pandas as pd
import polars as pl
import logging

logger = logging.getLogger (__name__)

class DataHandler:
    def __init__ (self, file_path):
        self.file_path = file_path
        self.df = None
        self.load_data ()

    def load_data (self):
        """Load and clean the Airbnb dataset."""
        try:
            self.df = pd.read_csv (self.file_path)
            logger.info (f"Loaded dataset with {len (self.df)} rows")
            # TO DO: Implement data cleaning (missing values, type conversion, outliers)
            # Convert price from strings to numbers
            if "price" in self.df.columns:
                self.df ["price"] = (
                    # Uses a regular expression (regex) to remove empty string, dollar signs, and commas
                    self.df ["price"].replace (r"[\$,]", "", regex = True)
                )

                # Converts values stored in 'price' col to numeric digits (float/int)
                self.df ["price"] = pd.to_numeric (
                    self.df ["price"],
                    # If a value cannot be converted, coerce replaces it w/ NaN 
                    errors = "coerce"
                )

                self.df.loc [
                    self.df ["price"] <= 0,
                    "price"
                ] = pd.NA

                # Remove price outliers using IQR
                prices = self.df ["price"].dropna ()

                q1 = prices.quantile (0.25)
                q3 = prices.quantile (0.75)
                iqr = q3 - q1

                lower_bound = max (0, q1 - 1.5 * iqr)
                upper_bound = q3 + 1.5 * iqr

            self.df = self.df [
                self.df ["price"].isna ()
                | self.df ["price"].between(
                    lower_bound,
                    upper_bound
                )
            ]

            # Fill useful categorical missing values
            for column in ["name", "room_type", "neighbourhood_cleansed"]:
                if column in self.df.columns:
                    self.df[column] = self.df[column].fillna("Unknown")

        except FileNotFoundError:
            logger.error (f"File {self.file_path} not found")
            raise

    def get_summary (self):
        """Return a dictionary with dataset summary statistics."""
        # TODO: Implement row count, column names, and missing values
        summary = {
            "row_count": len (self.df),
            "column_count": len (self.df.columns),
            "columns": self.df.columns.tolist (),
            "missing_values": self.df.isnull ().sum().to_dict()
        }
                   
        return summary

    def search_entries (self, column, value):
        """Return a list of dictionaries for entries matching criteria."""
        # TO DO: Implement search logic
        if column not in self.df.columns:
            raise ValueError (f"Column '{column}' does not exist")

        results = self.df [self.df [column] == value]

        # Returns a list of dicts where each dict represents a single row/record
        return results.to_dict (orient = "records")

    def filter_and_export (self, output_file, columns):
        """Export filtered DataFrame to CSV."""
        # TO DO: Implement column selection and export logic
        missing_columns = [
            column for column in columns if column not in self.df.columns
        ]

        if missing_columns:
            raise ValueError (
                f"Invalid columns: {missing_columns}"
            )

        filtered_df = self.df [columns]

        filtered_df.to_csv (
            output_file,
            index = False
        )

        return True 

    def get_aggregate (self, column):
        """Return a dictionary with aggregagted statistics by column."""
        # TO DO: Implement aggregation (i.e., mean price by neighborhood)
        if column not in self.df.columns:
            raise ValueError (f"Column '{column}' does not exist")

        aggregate = (
            self.df.dropna (subset = [column, "price"])
            .groupby (column)["price"]
            .mean ()
            .round (2)
        )

        return aggregate.to_dict ()

if __name__ == '__main__':
    handler = DataHandler ("data/raw/listings.csv")
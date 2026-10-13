import os
import logging
import plotly.express as px

logger = logging.getLogger (__name__)

class Visualization:
    def __init__ (self, output_dir = "output"):
        self.output_dir = output_dir
        os.makedirs (self.output_dir, exist_ok = True)

    def plot_price_distribution (self, df):
        try:
            if "price" not in df.columns:
                raise ValueError ("Price column not found")

            plot_df = df.dropna (subset = ["price"])
            plot_df = plot_df [plot_df ["price"] > 0]

            fig = px.histogram (
                plot_df,
                x = "price",
                nbins = 50,
                title = "Price Distribution"
            )

            output_file = os.path.join (
                self.output_dir,
                "price_distribution.png"
            )

            fig.write_image (
                output_file,
                format = "png",
                width = 800,
                height = 600
            )

            return True

        except Exception as e:
            logger.error (f"Plot error: {e}")
            return False

    def plot_average_price_by_room_type (self, df):
        try:
            required_columns = ["room_type", "price"]

            for column in required_columns:
                if column not in df.columns:
                    raise ValueError (
                        f"Column '{column}' not found"
                    )

            plot_df = (
                df.dropna (subset= ["room_type", "price"])
                .groupby ("room_type", as_index = False) ["price"]
                .mean ()
            )

            fig = px.bar (
                plot_df,
                x = "room_type",
                y = "price",
                title = "Average Price by Room Type"
            )

            output_file = os.path.join (
                self.output_dir,
                "average_price_by_room_type.png"
            )

            fig.write_image (
                output_file,
                format = "png",
                width = 800,
                height = 600
            )

            return True

        except Exception as e:
            logger.error (f"Plot error: {e}")
            return False


if __name__ == '__main__':
    from data_handler import DataHandler

    handler = DataHandler ("data/raw/listings/listings.csv")
    visualizer = Visualization ("output")

    print (visualizer.plot_price_distribution (handler.df))
    print (visualizer.plot_average_price_by_room_type (handler.df))
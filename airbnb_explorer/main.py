import argparse
from email import parser
import logging
from src.data_handler import DataHandler
from src.visualization import Visualization
from src.cli import CLI

logging.basicConfig (level = logging.INFO,
                     format = '%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger (__name__)

def main ():
    parser = argparse.ArgumentParser (description = 'Airbnb Listings Explorer')
    parser.add_argument ('--file', type = str, default = 'data/raw/listings.csv', help = 'Path to Airbnb CSV file')
    parser.add_argument ('--summary', action = 'store_true', help = 'Display data summary')
    parser.add_argument ('--search', nargs = 2, metavar = ('COLUMN', 'VALUE'), help = 'Search entries by column and value')
    parser.add_argument ('--export', type = str, help = 'Export filtered data to CSV (specify output file)')
    parser.add_argument ('--columns', nargs = '*', help = 'Columns to include in export')
    parser.add_argument ('--aggregate', type = str, choices = ['neighborhood', 'room_type'], help = 'Display aggregate data by column')
    parser.add_argument ('--plot', type = str, choices = ['price_dist', 'neighborhood'], help = 'Export plot as JPG/PNG')
    args = parser.parse_args ()

    try:
        dh = DataHandler (args.file)
        vis = Visualization ()
        cli = CLI (dh, vis)

        if args.summary:
            cli.display_summary ()
        elif args.search:
            cli.search_entries (args.search [0], args.search [1])
        elif args.export and args.columns:
            cli.export_data (args.export, args.columns)
        elif args.aggregate:
            cli.display_aggregate (args.aggregate)
        elif args.plot:
            cli.export_plot ()
        else: 
            parser.print_help ()

    except Exception as e:
        logger.error (f"Error: {str (e)}")
        raise

if __name__ == '__main__':
    main ()
import argparse
import logging
from src.data_handler import DataHandler
from src.visualization import Visualization

logger = logging.getLogger ()

class CLI:
    def __init__ (self, data_handler, visualization):
        self.dh = data_handler
        self.vis = visualization

    def display_summary (self):
        summary = self.dh.get_summary ()
        print ('----- Dataset Summary -----')
        print (f"Number of Rows: {summary ['row_count']}")
        print (f"Number of Columns: {summary ['column_count']}")
        for column, count in summary ['missing_values'].items ():
            if count > 0:
                print (f"Number of Missing Values: {column:<35}: {count:>8,}")

        # print ('--- Column Names ---')
        # for column in summary ['columns']:
        #     print (f'{column}')

    def search_entries (self, column, value):
        results = self.dh.search_entries (column, value)
        print ('----- Search Results -----')
        if not results:
            logger.info (f"No matching listings were found. ")
            return
        
        else:
            print (f"Matches Found: {len (results)}")

            for index, entry in enumerate (results, start = 1):
                # print (f"Column: {entry.get ('column', 'N/A')}")
                # entry.get ('column', 'N/A') returns N/A is the key does not exist
                print (f"--- Listing: {index} ---")
                print (f"Name: {entry.get ('name', 'N/A')}")
                print (f"Neighborhood: {entry.get ('neighbourhood_cleansed', 'N/A')}")
                print (f"Room Type: {entry.get ('room_type', 'N/A')}")
                print (f"Price: {entry.get ('price', 'N/A')}")
                print (f"URL: {entry.get ('listing_url', 'N/A')}")

    def export_data (self, output_file, columns):
        path = self.dh.filter_and_export (output_file, columns)
        if path == True:
            print ('----- Export Complete! -----')
            print (f"Output File: {output_file}")
        else:
            logging.error ("This file was unsuccessfully exported. ")
            return

    def display_aggregate (self, column):
        aggregate = self.dh.get_aggregate (column)
        print (f'----- Aggregate by {column} -----')
        print (aggregate)

    def export_plot (self):
        # Exports to data/plots/ directory
        df = self.dh.df
        plot1 = self.vis.plot_price_distribution (df)
        plot2 = self.vis.plot_average_price_by_room_type (df)
        print ('----- Plot Generation Successful! -----')
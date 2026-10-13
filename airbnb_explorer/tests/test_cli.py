# Python's built-in module for creating temporary files/directories
import tempfile
from pathlib import Path
from src.cli import CLI
from src.data_handler import DataHandler

def test_export ():
    with tempfile.TemporaryDirectory () as temp_dir:
        output_file = Path (temp_dir) / 'test_export.csv'
        
        dh = DataHandler ("data/raw/listings.csv")

        result = dh.filter_and_export

        # None replaces the positional argument assumed for visualization
        cli = CLI (dh, None)

        cli.export_data (
            str (output_file), 
                 ['name', 'price', 'room_type']
                 )

        assert output_file.exists ()
        print ("CLI export test passed! ")

if __name__ == '__main__':
    test_export ()
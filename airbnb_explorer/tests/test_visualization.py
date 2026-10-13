from unittest.mock import Mock
from src.cli import CLI

def test_plot ():
    handler = Mock ()
    visualizer = Mock ()

    cli = CLI (handler, visualizer)
    cli.export_plot ()

    visualizer.plot_price_distribution.assert_called_once_with (handler.df)
    visualizer.plot_average_price_by_room_type.assert_called_once_with (handler.df)

    print("Plot delegation test passed!")

if __name__ == '__main__':
    test_plot ()
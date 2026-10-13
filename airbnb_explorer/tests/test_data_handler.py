from src.data_handler import DataHandler

# load_data () tests
print (handler.df ["price"].head ())
print (handler.df ["price"].dtype)
print (handler.df ["price"].describe ())

# get_summary () tests
summary = handler.get_summary ()

print (summary)
print (summary ["row_count"])
print (summary ["column_count"])
print (summary ["columns"][:10])

# search_entries () tests
# Inspect a column with repeat values
print (handler.df ["room_type"].value_counts ())
results = handler.search_entries (
    "room_type",
    "Private room"
)

print (len (results))
print (results [:2])

# filter_and_export () tests
# NOTE: Every time data_handler.py executes, the contents of filtered_listings.csv will be overwritten
handler.filter_and_export (
    "filtered_listings.csv",
    ["name", "room_type", "price"]
)

# get_aggregate () tests
aggregate = handler.get_aggregate ("room_type")
print (aggregate)

# Test Handler
print (handler.df.head())
print (handler.df.shape)
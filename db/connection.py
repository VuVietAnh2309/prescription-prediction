from pymongo import MongoClient

# Kết nối đến MongoDB
client = MongoClient('mongodb://localhost:27017/')

def get_db():
    """ Return object """
    return client['Medical_drugs_v2']
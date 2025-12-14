from azure.cosmos import CosmosClient
import os

COSMOS_URL = os.environ.get("COSMOS_URL")
COSMOS_KEY = os.environ.get("COSMOS_KEY")
DATABASE_NAME = "serverlessdb"
CONTAINER_NAME = "items"

client = CosmosClient(COSMOS_URL, COSMOS_KEY)
database = client.create_database_if_not_exists(id=DATABASE_NAME)
container = database.create_container_if_not_exists(
    id=CONTAINER_NAME,
    partition_key="/id"
)

def insert_item(item: dict):
    container.upsert_item(item)

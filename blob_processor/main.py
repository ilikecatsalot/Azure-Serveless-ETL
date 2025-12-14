import logging
import json
import azure.functions as func
from function_app import app
from shared.schema import validate_record, normalize_record
from shared.cosmos_client import insert_item


@app.function_name(name="blob_processor")
@app.blob_trigger(
    arg_name="myblob",
    path="input/{name}",
    connection="AzureWebJobsStorage"
)
def blob_processor(myblob: func.InputStream):
    logging.info(f"Processing blob: {myblob.name}")

    data = json.loads(myblob.read())
    for record in data:
        if not validate_record(record):
            logging.warning("Invalid record skipped")
            continue

        insert_item(normalize_record(record))

    logging.info("Blob ETL completed")

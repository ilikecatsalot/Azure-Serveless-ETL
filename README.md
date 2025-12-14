# Azure Serverless Data Pipeline

This is a small Azure project I built to understand how event-driven serverless systems work using real cloud services.

## The idea is simple
- Upload a file
- Automatically process it
- Store the data
- Read it through an API

## What it does
- A JSON file is uploaded to an Azure Blob Storage container (`input`)
- A Blob-triggered Azure Function runs automatically
- The function validates and normalizes the data
- Valid records are stored in Azure Cosmos DB
- An HTTP-triggered Azure Function exposes the stored data as an API

## Tech used
- Python 3.11
- Azure Functions (Python v2 model)
- Azure Blob Storage
- Azure Cosmos DB (NoSQL, Free Tier)
- Azure Functions Core Tools (local dev)


## How to run locally

### Install dependencies
pip install -r requirements.txt



### Create local.settings.json 
{
"IsEncrypted": false,
"Values": {
"AzureWebJobsStorage": "<storage-connection-string>",
"FUNCTIONS_WORKER_RUNTIME": "python",
"COSMOS_URL": "<cosmos-uri>",
"COSMOS_KEY": "<cosmos-key>"
}
}


### Start the functions
func start



You should see both:
- blob_processor (blob trigger)
- api (HTTP trigger)

## Testing
Upload a JSON file to the `input` container:
[
{ "id": "1", "name": "Alice", "amount": 100 },
{ "id": "2", "name": "Bob", "amount": 250 }
]



Then open:
http://localhost:7071/api/api



## Notes
- Cosmos DB adds system fields (`_etag`, `_rid`, etc.), which are filtered out in the API
- Blob triggers only fire on new uploads
- Everything was tested locally against real Azure resources


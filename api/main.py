import json
import azure.functions as func
from function_app import app
from shared.cosmos_client import container


@app.function_name(name="api")
@app.route(route="api", methods=["GET"])
def api(req: func.HttpRequest):
    items = []
    for item in container.read_all_items():
        items.append({
            "id": item["id"],
            "name": item["name"],
            "amount": item["amount"]
        })

    return func.HttpResponse(
        json.dumps(items),
        mimetype="application/json",
        status_code=200
    )

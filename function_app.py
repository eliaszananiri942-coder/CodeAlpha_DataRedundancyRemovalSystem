import azure.functions as func
import json
import hashlib
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="dedup", methods=["POST"])
def data_dedup_api(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Processing deduplication request payload.")
    
    try:
        req_body = req.get_json()
        input_data = req_body.get("data", [])
        
        if not isinstance(input_data, list):
            return func.HttpResponse(
                json.dumps({"error": "Invalid format. 'data' parameter must be an array."}),
                status_code=400,
                mimetype="application/json"
            )
            
        seen_hashes = set()
        deduplicated_data = []
        duplicate_count = 0
        
        for item in input_data:
            item_str = json.dumps(item, sort_keys=True) if isinstance(item, (dict, list)) else str(item)
            item_hash = hashlib.sha256(item_str.encode('utf-8')).hexdigest()
            
            if item_hash not in seen_hashes:
                seen_hashes.add(item_hash)
                deduplicated_data.append(item)
            else:
                duplicate_count += 1
                
        metrics = {
            "status": "success",
            "original_count": len(input_data),
            "unique_count": len(deduplicated_data),
            "duplicates_removed": duplicate_count,
            "cleaned_data": deduplicated_data
        }
        
        return func.HttpResponse(
            json.dumps(metrics),
            status_code=200,
            mimetype="application/json"
        )
        
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Malformed JSON payload."}),
            status_code=400,
            mimetype="application/json"
        )
    except Exception as e:
        logging.error(f"Internal error: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": "Internal processing exception occurred."}),
            status_code=500,
            mimetype="application/json"
        )

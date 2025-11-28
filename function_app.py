import azure.functions as func
import logging
import requests

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="http1")
def http1(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    name = "myName"
    
# 2. Use requests to call an external API
    # Example: calling https://api.agify.io which predicts age from a name
    external_info = "no external data"
    if name:
        try:
            response = requests.get(
                "https://api.agify.io",
                params={"name": name},
                timeout=5
            )
            response.raise_for_status()
            data = response.json()
            age_guess = data.get("age")
            if age_guess is not None:
                external_info = f"(according to agify.io your age is probably around {age_guess})"
            else:
                external_info = "(agify.io didn't return an age guess)"
        except requests.RequestException as e:
            logging.error(f"External request failed: {e}")
            external_info = "(could not reach external API)"

    # 3. Build the response
    if name:
        body = f"Hello, {name}! This HTTP triggered function executed successfully. {external_info}"
    else:
        body = (
            "This HTTP triggered function executed successfully. "
            "Pass a name in the query string or in the request body for a personalized response."
        )

    return func.HttpResponse(body, status_code=200)
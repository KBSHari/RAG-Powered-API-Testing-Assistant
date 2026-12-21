
import re
from urllib.parse import urlsplit, parse_qsl


def extract_authentication(request, collection):
    """Extract authentication details without exposing credentials."""

    auth = request.get("auth")

    # Use collection-level authentication if request-level auth is absent
    if auth is None:
        auth = collection.get("auth")

    if not auth:
        return {
            "type": "No Auth",
            "configuration": []
        }

    auth_type = auth.get("type", "unknown")

    configuration = []

    for item in auth.get(auth_type, []):

        configuration.append({
            "key": item.get("key", ""),
            "value": "[REDACTED]"
        })

    return {
        "type": auth_type,
        "configuration": configuration
    }


def extract_headers(request):
    """Extract request headers and hide sensitive values."""

    headers = []

    # Headers that may contain credentials
    sensitive_headers = [
        "authorization",
        "x-api-key",
        "cookie",
        "set-cookie"
    ]

    for header in request.get("header", []):

        key = header.get("key", "")
        value = header.get("value", "")

        # Hide sensitive header values
        if key.lower() in sensitive_headers:
            value = "[REDACTED]"

        headers.append({
            **header,
            "value": value
        })

    return headers


def extract_scripts(item):
    """Extract request-level pre-request and test scripts."""

    pre_request_scripts = []
    test_scripts = []

    for event in item.get("event", []):

        script = event.get("script", {})
        script_content = script.get("exec", [])

        if isinstance(script_content, list):
            script_content = "\n".join(script_content)

        elif not isinstance(script_content, str):
            script_content = ""

        listen_type = event.get("listen", "").lower()

        if listen_type == "prerequest":
            pre_request_scripts.append(script_content)

        elif listen_type == "test":
            test_scripts.append(script_content)

    return pre_request_scripts, test_scripts


def parse_postman_collection(collection):
    """Extract API requests and their details from a Postman collection."""

    requests = []

    def process_items(items, folder_name=""):

        for item in items:

            # Process folders and their nested items
            if "item" in item:

                current_folder = item.get("name", "")

                if folder_name:
                    current_folder = f"{folder_name}/{current_folder}"

                process_items(item["item"], current_folder)

            # Process individual API requests
            elif "request" in item:

                request = item["request"]
                url_data = request.get("url", "")

                if isinstance(url_data, dict):
                    url = url_data.get("raw", "")
                    query_params = url_data.get("query", [])
                    path_variables = url_data.get("variable", [])

                else:
                    url = url_data
                    query_params = []
                    path_variables = []

                # Parse query parameters from the URL if needed
                if not query_params and url:

                    parsed_url = urlsplit(url)

                    query_params = [
                        {"key": key, "value": value}
                        for key, value in parse_qsl(
                            parsed_url.query,
                            keep_blank_values=True
                        )
                    ]

                # Extract path variables from the URL if needed
                if not path_variables and url:

                    path = urlsplit(url).path

                    path_variables = [
                        {"key": name}
                        for name in re.findall(
                            r":([a-zA-Z_]\w*)",
                            path
                        )
                    ]

                # Extract authentication and scripts
                authentication = extract_authentication(
                    request, collection
                )

                headers = extract_headers(request)

                pre_request_scripts, test_scripts = extract_scripts(item)

                # Store extracted API request details
                requests.append({
                    "folder": folder_name,
                    "name": item.get("name", "Unnamed Request"),
                    "method": request.get("method", ""),
                    "url": url,
                    "headers": headers,
                    "body": request.get("body", {}),
                    "query_params": query_params,
                    "path_variables": path_variables,
                    "authentication": authentication,
                    "pre_request_scripts": pre_request_scripts,
                    "test_scripts": test_scripts
                })

    process_items(collection.get("item", []))

    return requests


# Run this file directly to test Postman collection parsing
if __name__ == "__main__":

    from .postman_loader import load_postman_collection

    collection = load_postman_collection(
        "data/postman/sample-api-collection.json"
    )

    requests = parse_postman_collection(collection)

    print(f"Total API requests: {len(requests)}")

    for request in requests:

        print(f"\nName: {request['name']}")
        print(f"Folder: {request['folder']}")
        print(f"Method: {request['method']}")
        print(f"URL: {request['url']}")
        print(f"Query Parameters: {request['query_params']}")
        print(f"Path Variables: {request['path_variables']}")
        print(f"Authentication: {request['authentication']}")
        print(f"Headers: {request['headers']}")
        print(f"Pre-request Scripts: {request['pre_request_scripts']}")
        print(f"Post-response Test Scripts: {request['test_scripts']}")

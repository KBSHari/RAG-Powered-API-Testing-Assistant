
def convert_requests_to_chunks(requests, filename="postman-collection.json"):
    """Convert Postman API requests into searchable text chunks."""

    chunks = []

    for request in requests:

        # Get basic request details
        request_name = request.get("name", "Unnamed Request")
        folder = request.get("folder", "")
        method = request.get("method", "")
        url = request.get("url", "")

        # Extract request body
        body = request.get("body", {})
        raw_body = body.get("raw", "") if isinstance(body, dict) else ""

        # Extract headers
        headers = request.get("headers", [])

        header_text = "\n".join(
            f"{header.get('key', '')}: {header.get('value', '')}"
            for header in headers
        )

        # Extract query parameters
        query_params = request.get("query_params", [])

        query_text = "\n".join(
            f"{param.get('key', '')}: {param.get('value', '')}"
            for param in query_params
        )

        # Extract path variables
        path_variables = request.get("path_variables", [])

        path_text = "\n".join(
            variable.get("key", "")
            for variable in path_variables
        )

        # Extract authentication details
        authentication = request.get("authentication", {})
        auth_type = authentication.get("type", "No Auth")

        auth_config = "\n".join(
            f"{item.get('key', '')}: {item.get('value', '')}"
            for item in authentication.get("configuration", [])
        )

        # Extract pre-request scripts
        pre_request_scripts = request.get("pre_request_scripts", [])
        pre_request_text = "\n\n".join(pre_request_scripts)

        # Extract post-response test scripts
        test_scripts = request.get("test_scripts", [])
        test_text = "\n\n".join(test_scripts)

        # Build searchable content
        content = f"""
API Request: {request_name}
Folder: {folder}
Method: {method}
URL: {url}

Headers:
{header_text}

Query Parameters:
{query_text}

Path Variables:
{path_text}

Authentication Type:
{auth_type}

Authentication Configuration:
{auth_config}

Request Body:
{raw_body}

Pre-request Scripts:
{pre_request_text}

Post-response Test Scripts:
{test_text}
"""

        # Create one searchable chunk for this API request
        chunks.append({
            "content": content.strip(),
            "metadata": {
                "filename": filename,
                "section": request_name,
                "source_type": "postman",
                "method": method,
                "url": url,
                "folder": folder
            }
        })

    return chunks


# Run this file directly to test Postman chunk creation
if __name__ == "__main__":

    from .postman_loader import load_postman_collection
    from .postman_parser import parse_postman_collection

    collection = load_postman_collection(
        "data/postman/sample-api-collection.json"
    )

    requests = parse_postman_collection(collection)

    chunks = convert_requests_to_chunks(
        requests,
        filename="sample-api-collection.json"
    )

    print(f"Total Postman chunks created: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {index}")
        print(f"Filename: {chunk['metadata']['filename']}")
        print(f"Section: {chunk['metadata']['section']}")
        print(f"Content:\n{chunk['content']}")


import json

from pathlib import Path


def load_postman_collection(file_path):
    """Load a Postman collection from a JSON file."""

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        raise FileNotFoundError(f"Collection not found: {path}")

    # Check whether the path points to a file
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    # Read and parse the JSON file
    try:
        with path.open("r", encoding="utf-8") as file:
            collection = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in Postman collection: {path}"
        ) from error

    # Check basic Postman collection structure
    if (
        not isinstance(collection, dict)
        or "info" not in collection
        or "item" not in collection
        or not isinstance(collection["info"], dict)
        or not isinstance(collection["item"], list)
    ):
        raise ValueError("Invalid Postman collection structure.")

    return collection


# Run this file directly to test collection loading
if __name__ == "__main__":

    collection = load_postman_collection(
        "data/postman/sample-api-collection.json"
    )

    print(f"Collection loaded: {collection['info'].get('name', 'Unknown')}")

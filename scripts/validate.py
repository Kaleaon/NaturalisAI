import json
import jsonschema
import sys
import os

def validate_json(schema_file, data_file):
    """
    Validates a JSON data file against a JSON schema.
    """
    with open(schema_file, 'r') as f:
        schema = json.load(f)

    with open(data_file, 'r') as f:
        data = json.load(f)

    try:
        jsonschema.validate(instance=data, schema=schema)
        print(f"Validation successful: {data_file} conforms to {schema_file}")
        return True
    except jsonschema.exceptions.ValidationError as err:
        print(f"Validation failed: {data_file} does not conform to {schema_file}")
        print(err)
        return False

def validate_directory(schema_file, data_directory):
    """
    Validates all .json files in a directory against a JSON schema.
    """
    all_valid = True
    for filename in os.listdir(data_directory):
        if filename.endswith(".json"):
            data_file = os.path.join(data_directory, filename)
            if not validate_json(schema_file, data_file):
                all_valid = False
    return all_valid

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python validate.py <schema_file> <data_directory_or_file>")
        sys.exit(1)

    schema_file = sys.argv[1]
    path = sys.argv[2]

    if os.path.isdir(path):
        if not validate_directory(schema_file, path):
            sys.exit(1)
    elif os.path.isfile(path):
        if not validate_json(schema_file, path):
            sys.exit(1)
    else:
        print(f"Error: Path is not a valid file or directory: {path}")
        sys.exit(1)

import json
from datetime import datetime

def process_metadata(text, entities):
    metadata = {
        "entities": entities,
        "length": len(text),
        "timestamp": datetime.now().isoformat()
    }
    # Standardize categories
    if 'ORG' in entities:
        metadata['category'] = 'business'
    return metadata

ents = {'ORG': ['Tesla']}
meta = process_metadata("Sample text", ents)
print("Processed metadata:", json.dumps(meta, indent=2))
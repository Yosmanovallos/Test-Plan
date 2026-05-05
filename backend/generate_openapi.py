import json
import yaml
import os
from fastapi.openapi.utils import get_openapi
from app.main import app

def generate_openapi_spec():
    openapi_schema = get_openapi(
        title="Test Management System API",
        version="1.0.0",
        description="OpenAPI Contract for the Test Management System",
        routes=app.routes,
    )
    
    # Save as JSON
    os.makedirs("../docs", exist_ok=True)
    with open("../docs/openapi.json", "w") as f:
        json.dump(openapi_schema, f, indent=2)
        
    # Generate simple markdown
    md_content = "# API Contract\n\n"
    for path, path_data in openapi_schema["paths"].items():
        for method, operation in path_data.items():
            tags = ", ".join(operation.get("tags", []))
            md_content += f"## [{method.upper()}] {path}\n"
            md_content += f"**Tags**: {tags}\n\n"
            md_content += f"**Summary**: {operation.get('summary', '')}\n\n"
            
    with open("../docs/api-contract.md", "w") as f:
        f.write(md_content)
        
    print("Generated docs/api-contract.md and docs/openapi.json")

if __name__ == "__main__":
    generate_openapi_spec()

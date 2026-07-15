from typing import Type, Optional, Dict, Any

import requests
from pydantic import BaseModel, Field

from crewai.tools import BaseTool


class DataToolInput(BaseModel):
    """Input schema for DataTool"""

    url: str = Field(..., description="REST API endpoint")

    method: str = Field(
        default="GET",
        description="HTTP method (GET, POST, PUT, DELETE)"
    )

    headers: Optional[Dict[str, str]] = Field(
        default=None,
        description="HTTP headers"
    )

    params: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Query parameters"
    )

    body: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Request body"
    )

    timeout: int = Field(
        default=30,
        description="Request timeout in seconds"
    )


class DataTool(BaseTool):
    name: str = "REST API Tool"

    description: str = (
        "Calls any REST API endpoint and returns the JSON response."
    )

    args_schema: Type[BaseModel] = DataToolInput

    def _run(
        self,
        url: str,
        method: str = "GET",
        headers=None,
        params=None,
        body=None,
        timeout: int = 30,
    ) -> str:

        method = method.upper()

        try:

            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                params=params,
                json=body,
                timeout=timeout,
            )

            response.raise_for_status()

            try:
                return response.json()
            except Exception:
                return response.text

        except Exception as e:
            return f"Request failed: {str(e)}"
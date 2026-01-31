from pydantic import BaseModel
from typing import Dict, Optional

class BrowserCommand(BaseModel):
    action: str
    args: Optional[Dict[str, str]] = {}

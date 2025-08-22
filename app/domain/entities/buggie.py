from dataclasses import dataclass
from typing import Optional
from app.domain.value_objects.buggie_code import BuggieCode
from app.domain.value_objects.description_bugguie import DescriptionBuggie


@dataclass
class Buggie:
    id: Optional[int]
    code: BuggieCode
    description: DescriptionBuggie
    is_available: bool = True
    active: bool = True

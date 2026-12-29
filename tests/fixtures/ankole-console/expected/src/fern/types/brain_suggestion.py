

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainSuggestion(UniversalBaseModel):
    created_at: str
    evidence_count: int
    id: str
    kind: str
    rationale: typing.Optional[str] = None
    status: str
    target_type: typing.Optional[str] = None
    term: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

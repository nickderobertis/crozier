

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DirectoryEventItem(UniversalBaseModel):
    event_id: str
    event_type: str
    external_ids: typing.List[str]
    id: str
    inserted_at: str
    last_error: typing.Optional[str] = None
    processed_at: typing.Optional[str] = None
    provider_time: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    review_reason: typing.Optional[str] = None
    reviewed_by: typing.Optional[str] = None
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

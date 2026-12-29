

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue


class AccessReviewGrant(UniversalBaseModel):
    action: str
    condition: typing.Optional[JsonValue] = None
    group_id: typing.Optional[str] = None
    id: str
    principal_uid: typing.Optional[str] = None
    resource_pattern: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

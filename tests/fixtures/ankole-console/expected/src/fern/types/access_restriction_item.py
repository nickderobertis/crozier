

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AccessRestrictionItem(UniversalBaseModel):
    cleared_at: typing.Optional[str] = None
    id: str
    inserted_at: str
    provider_time: typing.Optional[str] = None
    reason: str
    recovery_verified_at: typing.Optional[str] = None
    source: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AtsCandidate(UniversalBaseModel):
    id: typing.Optional[int] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    talent_pool: typing.Optional[bool] = None
    created_at: typing.Optional[str] = None
    updated_at: typing.Optional[str] = None
    source: typing.Optional[str] = None
    medium: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

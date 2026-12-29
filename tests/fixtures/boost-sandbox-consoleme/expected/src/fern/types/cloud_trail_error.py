

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloudTrailError(UniversalBaseModel):
    event_call: typing.Optional[str] = None
    resource: typing.Optional[str] = None
    generated_policy: typing.Optional[typing.Dict[str, typing.Any]] = None
    count: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

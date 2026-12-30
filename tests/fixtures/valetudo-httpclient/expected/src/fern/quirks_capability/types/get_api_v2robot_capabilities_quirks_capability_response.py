

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2RobotCapabilitiesQuirksCapabilityResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    options: typing.Optional[typing.List[str]] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

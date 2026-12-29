

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PortDev_Dev1G(UniversalBaseModel):
    type: typing.Literal["dev1g"] = "dev1g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortDev_Dev2G5(UniversalBaseModel):
    type: typing.Literal["dev2g5"] = "dev2g5"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortDev_Dev10G(UniversalBaseModel):
    type: typing.Literal["dev10g"] = "dev10g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PortDev = typing_extensions.Annotated[
    typing.Union[PortDev_Dev1G, PortDev_Dev2G5, PortDev_Dev10G], pydantic.Field(discriminator="type")
]

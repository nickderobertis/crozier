

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .key_value_input import KeyValueInput


class LocalTransport_Stdio(UniversalBaseModel):
    """
    Transport protocol configuration for local/package context
    """

    type: typing.Literal["stdio"] = "stdio"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LocalTransport_StreamableHttp(UniversalBaseModel):
    """
    Transport protocol configuration for local/package context
    """

    type: typing.Literal["streamable-http"] = "streamable-http"
    url: str
    headers: typing.Optional[typing.List[KeyValueInput]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LocalTransport_Sse(UniversalBaseModel):
    """
    Transport protocol configuration for local/package context
    """

    type: typing.Literal["sse"] = "sse"
    url: str
    headers: typing.Optional[typing.List[KeyValueInput]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


LocalTransport = typing_extensions.Annotated[
    typing.Union[LocalTransport_Stdio, LocalTransport_StreamableHttp, LocalTransport_Sse],
    pydantic.Field(discriminator="type"),
]

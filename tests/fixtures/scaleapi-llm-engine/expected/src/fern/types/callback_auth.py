

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CallbackAuth_Basic(UniversalBaseModel):
    kind: typing.Literal["basic"] = "basic"
    username: str
    password: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CallbackAuth_Mtls(UniversalBaseModel):
    kind: typing.Literal["mtls"] = "mtls"
    cert: str
    key: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CallbackAuth = typing_extensions.Annotated[
    typing.Union[CallbackAuth_Basic, CallbackAuth_Mtls], pydantic.Field(discriminator="kind")
]

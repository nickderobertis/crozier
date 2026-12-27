

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .key_store_type import KeyStoreType


class SecretContent_BasicAuth(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["basicAuth"] = "basicAuth"
    username: str
    password: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_ApiKey(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["apiKey"] = "apiKey"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_JwtToken(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["jwtToken"] = "jwtToken"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_PrivateKey(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["privateKey"] = "privateKey"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_SecretKey(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["secretKey"] = "secretKey"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_KeyStore(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["keyStore"] = "keyStore"
    key_store_type: typing_extensions.Annotated[
        KeyStoreType, FieldMetadata(alias="keyStoreType"), pydantic.Field(alias="keyStoreType")
    ]
    content: str
    password: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_KeyValue(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["keyValue"] = "keyValue"
    content: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SecretContent_Generic(UniversalBaseModel):
    """
    Secret content dependent on secret type
    """

    type: typing.Literal["generic"] = "generic"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SecretContent = typing_extensions.Annotated[
    typing.Union[
        SecretContent_BasicAuth,
        SecretContent_ApiKey,
        SecretContent_JwtToken,
        SecretContent_PrivateKey,
        SecretContent_SecretKey,
        SecretContent_KeyStore,
        SecretContent_KeyValue,
        SecretContent_Generic,
    ],
    pydantic.Field(discriminator="type"),
]

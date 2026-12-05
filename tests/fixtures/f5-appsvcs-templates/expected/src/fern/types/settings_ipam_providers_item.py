

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ipam_generic_release_method import IpamGenericReleaseMethod
from .ipam_infoblox_release_method import IpamInfobloxReleaseMethod


class SettingsIpamProvidersItem_Infoblox(UniversalBaseModel):
    service_type: typing_extensions.Annotated[
        typing.Literal["Infoblox"], FieldMetadata(alias="serviceType"), pydantic.Field(alias="serviceType")
    ] = "Infoblox"
    name: typing.Optional[str] = None
    host: typing.Optional[str] = None
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    retrieve_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrieveUrl"), pydantic.Field(alias="retrieveUrl")
    ] = None
    retrieve_body: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrieveBody"), pydantic.Field(alias="retrieveBody")
    ] = None
    retrieve_path_query: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrievePathQuery"), pydantic.Field(alias="retrievePathQuery")
    ] = None
    retrieve_ref_path_query: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrieveRefPathQuery"), pydantic.Field(alias="retrieveRefPathQuery")
    ] = None
    release_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseUrl"), pydantic.Field(alias="releaseUrl")
    ] = None
    release_body: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseBody"), pydantic.Field(alias="releaseBody")
    ] = None
    release_method: typing_extensions.Annotated[
        typing.Optional[IpamInfobloxReleaseMethod],
        FieldMetadata(alias="releaseMethod"),
        pydantic.Field(alias="releaseMethod"),
    ] = None
    auth_header_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authHeaderName"), pydantic.Field(alias="authHeaderName")
    ] = None
    auth_header_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authHeaderValue"), pydantic.Field(alias="authHeaderValue")
    ] = None
    api_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiVersion"), pydantic.Field(alias="apiVersion")
    ] = None
    network: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SettingsIpamProvidersItem_Generic(UniversalBaseModel):
    service_type: typing_extensions.Annotated[
        typing.Literal["Generic"], FieldMetadata(alias="serviceType"), pydantic.Field(alias="serviceType")
    ] = "Generic"
    name: typing.Optional[str] = None
    host: typing.Optional[str] = None
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    retrieve_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrieveUrl"), pydantic.Field(alias="retrieveUrl")
    ] = None
    retrieve_body: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrieveBody"), pydantic.Field(alias="retrieveBody")
    ] = None
    retrieve_path_query: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrievePathQuery"), pydantic.Field(alias="retrievePathQuery")
    ] = None
    retrieve_ref_path_query: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="retrieveRefPathQuery"), pydantic.Field(alias="retrieveRefPathQuery")
    ] = None
    release_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseUrl"), pydantic.Field(alias="releaseUrl")
    ] = None
    release_body: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseBody"), pydantic.Field(alias="releaseBody")
    ] = None
    release_method: typing_extensions.Annotated[
        typing.Optional[IpamGenericReleaseMethod],
        FieldMetadata(alias="releaseMethod"),
        pydantic.Field(alias="releaseMethod"),
    ] = None
    auth_header_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authHeaderName"), pydantic.Field(alias="authHeaderName")
    ] = None
    auth_header_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authHeaderValue"), pydantic.Field(alias="authHeaderValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SettingsIpamProvidersItem = typing_extensions.Annotated[
    typing.Union[SettingsIpamProvidersItem_Infoblox, SettingsIpamProvidersItem_Generic],
    pydantic.Field(discriminator="service_type"),
]

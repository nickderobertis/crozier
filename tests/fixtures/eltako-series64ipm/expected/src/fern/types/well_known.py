

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_object import ApiObject
from .app_object import AppObject


class WellKnown(UniversalBaseModel):
    """
    Well known object
    """

    api: typing.Optional[ApiObject] = None
    compatible_apps: typing_extensions.Annotated[
        typing.Optional[typing.List[AppObject]],
        FieldMetadata(alias="compatibleApps"),
        pydantic.Field(alias="compatibleApps", description="Other apps to use this device with"),
    ] = None
    """
    Other apps to use this device with
    """

    concurrent_connections: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="concurrentConnections"),
        pydantic.Field(alias="concurrentConnections", description="API can be used by multiple clients in parallel"),
    ] = None
    """
    API can be used by multiple clients in parallel
    """

    concurrent_requests: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="concurrentRequests"),
        pydantic.Field(alias="concurrentRequests", description="API can process multiple requests asynchronously"),
    ] = None
    """
    API can process multiple requests asynchronously
    """

    preferred_app: typing_extensions.Annotated[
        typing.Optional[AppObject], FieldMetadata(alias="preferredApp"), pydantic.Field(alias="preferredApp")
    ] = None
    supported_apis: typing_extensions.Annotated[
        typing.Optional[typing.List[ApiObject]],
        FieldMetadata(alias="supportedApis"),
        pydantic.Field(alias="supportedApis", description="Additionally supported API versions and services"),
    ] = None
    """
    Additionally supported API versions and services
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ipam_generic_release_method import IpamGenericReleaseMethod


class IpamGeneric(UniversalBaseModel):
    """
    IPAM Provider settings - Generic.
    """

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

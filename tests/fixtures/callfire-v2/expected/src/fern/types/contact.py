

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Contact(UniversalBaseModel):
    """
    Represents a contact in CallFire platform. Contains info about the people you want to contact. It allows you to store a user-defined properties for each contact
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    A deleted contact, deleted contacts are hidden from search results
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId", description="An external id of a contact for syncing with external sources"),
    ] = None
    """
    An external id of a contact for syncing with external sources
    """

    external_system: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalSystem"),
        pydantic.Field(alias="externalSystem", description="External system that external id refers to"),
    ] = None
    """
    External system that external id refers to
    """

    extra_phone1: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="extraPhone1"),
        pydantic.Field(
            alias="extraPhone1", description="Phone number in E.164 format (11-digit). Example: 12132000384"
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    extra_phone2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="extraPhone2"),
        pydantic.Field(
            alias="extraPhone2", description="Phone number in E.164 format (11-digit). Example: 12132000384"
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    extra_phone3: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="extraPhone3"),
        pydantic.Field(
            alias="extraPhone3", description="Phone number in E.164 format (11-digit). Example: 12132000384"
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(alias="firstName", description="A first name of a contact"),
    ] = None
    """
    A first name of a contact
    """

    home_phone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homePhone"),
        pydantic.Field(alias="homePhone", description="Phone number in E.164 format (11-digit). Example: 12132000384"),
    ] = None
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a contact
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastName"),
        pydantic.Field(alias="lastName", description="A last name of a contact"),
    ] = None
    """
    A last name of a contact
    """

    mobile_phone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mobilePhone"),
        pydantic.Field(
            alias="mobilePhone", description="Phone number in E.164 format (11-digit). Example: 12132000384"
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    properties: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Map of user-defined string properties for contact
    """

    work_phone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="workPhone"),
        pydantic.Field(alias="workPhone", description="Phone number in E.164 format (11-digit). Example: 12132000384"),
    ] = None
    """
    Phone number in E.164 format (11-digit). Example: 12132000384
    """

    zipcode: typing.Optional[str] = pydantic.Field(default=None)
    """
    A Zip code of a contact
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

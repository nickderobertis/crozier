

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact_channel import ContactChannel


class Stakeholder(UniversalBaseModel):
    """
    Stakeholder
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(alias="externalId", description="External id for the stakeholder"),
    ] = None
    """
    External id for the stakeholder
    """

    external_id_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalIdType"),
        pydantic.Field(alias="externalIdType", description="Type of external id"),
    ] = None
    """
    Type of external id
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Role of the stakeholder on the errand
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(alias="firstName", description="First name"),
    ] = None
    """
    First name
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="Last name")
    ] = None
    """
    Last name
    """

    organization_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="organizationName"),
        pydantic.Field(alias="organizationName", description="Organization name"),
    ] = None
    """
    Organization name
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Address
    """

    care_of: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="careOf"), pydantic.Field(alias="careOf", description="Care of")
    ] = None
    """
    Care of
    """

    zip_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="zipCode"), pydantic.Field(alias="zipCode", description="Zip code")
    ] = None
    """
    Zip code
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country
    """

    contact_channels: typing_extensions.Annotated[
        typing.Optional[typing.List[ContactChannel]],
        FieldMetadata(alias="contactChannels"),
        pydantic.Field(alias="contactChannels", description="Contact channels for the stakeholder"),
    ] = None
    """
    Contact channels for the stakeholder
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

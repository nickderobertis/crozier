

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact_channel import ContactChannel


class ContactSetting(UniversalBaseModel):
    """
    ContactSetting model
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the contact setting
    """

    party_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partyId"),
        pydantic.Field(
            alias="partyId", description="ID of the person or organization to which the contact setting applies"
        ),
    ] = None
    """
    ID of the person or organization to which the contact setting applies
    """

    municipality_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="municipalityId"),
        pydantic.Field(alias="municipalityId", description="Municipality ID"),
    ] = None
    """
    Municipality ID
    """

    created_by_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdById"),
        pydantic.Field(
            alias="createdById",
            description="ID of the contact setting that created this instance. Applicable for virtual contact settings.",
        ),
    ] = None
    """
    ID of the contact setting that created this instance. Applicable for virtual contact settings.
    """

    alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    Alias for the person or organization to which the contact setting applies
    """

    virtual: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Shows if the contact setting is virtual or not. A virtual instance doesn't have a partyId (i.e. doesn't have a direct relation to a real person/organization)
    """

    contact_channels: typing_extensions.Annotated[
        typing.Optional[typing.List[ContactChannel]],
        FieldMetadata(alias="contactChannels"),
        pydantic.Field(
            alias="contactChannels", description="List of contact channels connected to this contact setting"
        ),
    ] = None
    """
    List of contact channels connected to this contact setting
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when contact setting was created
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when contact setting was last modified
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

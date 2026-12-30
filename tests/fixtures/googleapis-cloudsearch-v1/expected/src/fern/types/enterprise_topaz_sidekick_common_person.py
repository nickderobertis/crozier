

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_common_person_birthday import EnterpriseTopazSidekickCommonPersonBirthday


class EnterpriseTopazSidekickCommonPerson(UniversalBaseModel):
    """
    Common representation of a person.
    """

    birthday: typing.Optional[EnterpriseTopazSidekickCommonPersonBirthday] = pydantic.Field(default=None)
    """
    The birthday.
    """

    cell_phone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cellPhone"),
        pydantic.Field(alias="cellPhone", description="Cell phone number."),
    ] = None
    """
    Cell phone number.
    """

    department: typing.Optional[str] = pydantic.Field(default=None)
    """
    The department the person works in (e.g. Engineering).
    """

    desk_location: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deskLocation"),
        pydantic.Field(alias="deskLocation", description="Desk location (e.g. US-MTV-PR55-5-5B1I)."),
    ] = None
    """
    Desk location (e.g. US-MTV-PR55-5-5B1I).
    """

    desk_phone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deskPhone"),
        pydantic.Field(alias="deskPhone", description="Work desk phone number."),
    ] = None
    """
    Work desk phone number.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The full name."),
    ] = None
    """
    The full name.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email.
    """

    family_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="familyName"),
        pydantic.Field(alias="familyName", description="The last name."),
    ] = None
    """
    The last name.
    """

    full_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fullAddress"),
        pydantic.Field(
            alias="fullAddress",
            description="The fully formatted address (e.g. 1255 Pear Avenue, Mountain View 94043, United States).",
        ),
    ] = None
    """
    The fully formatted address (e.g. 1255 Pear Avenue, Mountain View 94043, United States).
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(
            alias="gaiaId", description="This field is deprecated. The obfuscated_id should be used instead."
        ),
    ] = None
    """
    This field is deprecated. The obfuscated_id should be used instead.
    """

    given_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="givenName"),
        pydantic.Field(alias="givenName", description="The first name."),
    ] = None
    """
    The first name.
    """

    job_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobTitle"),
        pydantic.Field(alias="jobTitle", description="The person's job title (e.g. Software Engineer)."),
    ] = None
    """
    The person's job title (e.g. Software Engineer).
    """

    manager: typing.Optional["EnterpriseTopazSidekickCommonPerson"] = pydantic.Field(default=None)
    """
    The manager.
    """

    obfuscated_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obfuscatedId"),
        pydantic.Field(alias="obfuscatedId", description="The obfuscated GAIA ID."),
    ] = None
    """
    The obfuscated GAIA ID.
    """

    photo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photoUrl"),
        pydantic.Field(alias="photoUrl", description="The URL for the Focus profile picture."),
    ] = None
    """
    The URL for the Focus profile picture.
    """

    street_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streetAddress"),
        pydantic.Field(alias="streetAddress", description="The street address (e.g. 1255 Pear Avenue)."),
    ] = None
    """
    The street address (e.g. 1255 Pear Avenue).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickCommonPerson)



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_person_affinity_level import EnterpriseTopazSidekickPersonAffinityLevel
from .enterprise_topaz_sidekick_person_attending_status import EnterpriseTopazSidekickPersonAttendingStatus


class EnterpriseTopazSidekickPerson(UniversalBaseModel):
    """
    Person.
    """

    affinity_level: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPersonAffinityLevel],
        FieldMetadata(alias="affinityLevel"),
        pydantic.Field(
            alias="affinityLevel", description="The level of affinity this person has with the requesting user."
        ),
    ] = None
    """
    The level of affinity this person has with the requesting user.
    """

    attending_status: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPersonAttendingStatus],
        FieldMetadata(alias="attendingStatus"),
        pydantic.Field(
            alias="attendingStatus", description="Attendance status of the person when included in a meeting event."
        ),
    ] = None
    """
    Attendance status of the person when included in a meeting event.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gaiaId"), pydantic.Field(alias="gaiaId", description="Gaia id.")
    ] = None
    """
    Gaia id.
    """

    is_group: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGroup"),
        pydantic.Field(alias="isGroup", description="Whether the invitee is a group."),
    ] = None
    """
    Whether the invitee is a group.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name.
    """

    obfuscated_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obfuscatedGaiaId"),
        pydantic.Field(alias="obfuscatedGaiaId", description="Obfuscated Gaia id."),
    ] = None
    """
    Obfuscated Gaia id.
    """

    photo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photoUrl"),
        pydantic.Field(alias="photoUrl", description="Absolute URL to the profile photo of the person."),
    ] = None
    """
    Absolute URL to the profile photo of the person.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

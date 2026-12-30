

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_name import AppsPeopleOzExternalMergedpeopleapiName


class AssistantApiSettingsLinkedUser(UniversalBaseModel):
    """
    Represents the profile of the user who has signed in onto this device. Next id: 5
    """

    cast_linking_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="castLinkingTime"),
        pydantic.Field(
            alias="castLinkingTime", description="Time of linking of the device with the user provided by Cast."
        ),
    ] = None
    """
    Time of linking of the device with the user provided by Cast.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary email address of the user.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gaiaId"), pydantic.Field(alias="gaiaId")
    ] = None
    names: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiName]] = pydantic.Field(default=None)
    """
    Supports features which depend on profile name, when no matching contact is found.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_interaction_settings_interaction import (
    AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiInteractionSettings(UniversalBaseModel):
    """
    Defines interactions that are allowed or disallowed with this person.
    """

    allowed: typing.Optional[bool] = None
    interaction: typing.Optional[AppsPeopleOzExternalMergedpeopleapiInteractionSettingsInteraction] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

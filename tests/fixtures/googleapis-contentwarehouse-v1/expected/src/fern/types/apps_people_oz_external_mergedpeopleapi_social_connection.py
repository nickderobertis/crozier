

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_social_connection_type_item import (
    AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem,
)


class AppsPeopleOzExternalMergedpeopleapiSocialConnection(UniversalBaseModel):
    """
    The social connection of this person to the viewer. NOTE: this is used by go/starlight, but not actually used or returned in PeopleAPI. See b/27281119 for context.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    type: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

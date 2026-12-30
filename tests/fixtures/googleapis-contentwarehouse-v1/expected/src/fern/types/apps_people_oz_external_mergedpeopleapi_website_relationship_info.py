

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_website_relationship_info_type import (
    AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType,
)


class AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfo(UniversalBaseModel):
    type: typing.Optional[AppsPeopleOzExternalMergedpeopleapiWebsiteRelationshipInfoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

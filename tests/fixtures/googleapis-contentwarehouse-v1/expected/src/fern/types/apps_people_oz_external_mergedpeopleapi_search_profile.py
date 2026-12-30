

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_search_profile_data import SocialGraphApiProtoSearchProfileData


class AppsPeopleOzExternalMergedpeopleapiSearchProfile(UniversalBaseModel):
    """
    Profile for Janata and Search. go/janata-profile-in-sgbe
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    search_profile_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoSearchProfileData],
        FieldMetadata(alias="searchProfileData"),
        pydantic.Field(alias="searchProfileData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

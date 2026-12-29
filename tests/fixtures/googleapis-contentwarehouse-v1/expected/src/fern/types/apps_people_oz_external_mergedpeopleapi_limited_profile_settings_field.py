

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_limited_profile_settings import SocialGraphApiProtoLimitedProfileSettings


class AppsPeopleOzExternalMergedpeopleapiLimitedProfileSettingsField(UniversalBaseModel):
    limited_profile_settings: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoLimitedProfileSettings],
        FieldMetadata(alias="limitedProfileSettings"),
        pydantic.Field(alias="limitedProfileSettings"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

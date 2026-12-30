

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_pronoun_data import SocialGraphApiProtoPronounData


class AppsPeopleOzExternalMergedpeopleapiPronoun(UniversalBaseModel):
    """
    Message to represent a user's set of preferred pronouns, see go/pronouns-backend.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    pronoun_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPronounData],
        FieldMetadata(alias="pronounData"),
        pydantic.Field(alias="pronounData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

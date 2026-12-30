

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_date import GoogleTypeDate
from .social_graph_api_proto_search_profile_entity import SocialGraphApiProtoSearchProfileEntity


class SocialGraphApiProtoSearchProfileEducation(UniversalBaseModel):
    """
    Wraps information about a user's eductational background.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate], FieldMetadata(alias="endTime"), pydantic.Field(alias="endTime")
    ] = None
    field_of_study: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialGraphApiProtoSearchProfileEntity]],
        FieldMetadata(alias="fieldOfStudy"),
        pydantic.Field(alias="fieldOfStudy"),
    ] = None
    institution: typing.Optional[SocialGraphApiProtoSearchProfileEntity] = None
    start_time: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate], FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

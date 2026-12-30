

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_date import GoogleTypeDate
from .social_graph_api_proto_search_profile_entity import SocialGraphApiProtoSearchProfileEntity
from .social_graph_api_proto_search_profile_location_info import SocialGraphApiProtoSearchProfileLocationInfo
from .social_graph_api_proto_search_profile_location_type import SocialGraphApiProtoSearchProfileLocationType


class SocialGraphApiProtoSearchProfileLocation(UniversalBaseModel):
    """
    Wraps information about a user's location, if they have chosen to share it on their SearchCard.
    """

    end_time: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate], FieldMetadata(alias="endTime"), pydantic.Field(alias="endTime")
    ] = None
    length_of_stay: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lengthOfStay"), pydantic.Field(alias="lengthOfStay")
    ] = None
    place: typing.Optional[SocialGraphApiProtoSearchProfileEntity] = None
    point: typing.Optional[SocialGraphApiProtoSearchProfileLocationInfo] = None
    start_time: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate], FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime")
    ] = None
    type: typing.Optional[SocialGraphApiProtoSearchProfileLocationType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

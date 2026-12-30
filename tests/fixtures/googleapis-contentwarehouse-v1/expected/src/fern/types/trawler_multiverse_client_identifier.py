

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_multiverse_client_identifier_traffic_type import TrawlerMultiverseClientIdentifierTrafficType


class TrawlerMultiverseClientIdentifier(UniversalBaseModel):
    """
    Contain Multiverse client information, such as topic name. Can include other information such as crawl policy id in the future.
    """

    topic_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="topicName"), pydantic.Field(alias="topicName")
    ] = None
    traffic_type: typing_extensions.Annotated[
        typing.Optional[TrawlerMultiverseClientIdentifierTrafficType],
        FieldMetadata(alias="trafficType"),
        pydantic.Field(alias="trafficType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

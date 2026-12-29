

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1PublishAction(UniversalBaseModel):
    """
    Represents the action responsible for publishing messages to a Pub/Sub topic.
    """

    messages: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Messages to be published.
    """

    topic_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topicId"),
        pydantic.Field(
            alias="topicId", description="The topic id in the Pub/Sub service for which messages will be published to."
        ),
    ] = None
    """
    The topic id in the Pub/Sub service for which messages will be published to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

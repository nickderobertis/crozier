

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefTaskDetails(UniversalBaseModel):
    """
    Information about what the raters saw, how the information was presented to them, or how they interacted with the task. Next id: 6
    """

    experiment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="experimentId"),
        pydantic.Field(
            alias="experimentId",
            description="The id of the experiment in case we are dealing with a refx data experiment. Should only be set in case of data experiments to gather topicality ratings, in order to allow separating these ratings from regular ratings.",
        ),
    ] = None
    """
    The id of the experiment in case we are dealing with a refx data experiment. Should only be set in case of data experiments to gather topicality ratings, in order to allow separating these ratings from regular ratings.
    """

    last_submit_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastSubmitTimestamp"), pydantic.Field(alias="lastSubmitTimestamp")
    ] = None
    topic_description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="topicDescription"), pydantic.Field(alias="topicDescription")
    ] = None
    topic_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="topicName"), pydantic.Field(alias="topicName")
    ] = None
    topic_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="topicUrl"), pydantic.Field(alias="topicUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class TeamworkActivityTopic(UniversalBaseModel):
    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(
            alias="webUrl",
            description="The link the user clicks when they select the notification. Optional when source is entityUrl; required when source is text",
        ),
    ] = None
    """
    The link the user clicks when they select the notification. Optional when source is entityUrl; required when source is text
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    source: typing.Optional["TeamworkActivityTopicSource"] = pydantic.Field(default=None)
    """
    Type of source. The possible values are: entityUrl, text. For supported Microsoft Graph URLs, use entityUrl. For custom text, use text
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The topic value. If the value of the source property is entityUrl, this must be a Microsoft Graph URL. If the value is text, this must be a plain text value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .teamwork_activity_topic_source import TeamworkActivityTopicSource

update_forward_refs(TeamworkActivityTopic, TeamworkActivityTopicSource=TeamworkActivityTopicSource)

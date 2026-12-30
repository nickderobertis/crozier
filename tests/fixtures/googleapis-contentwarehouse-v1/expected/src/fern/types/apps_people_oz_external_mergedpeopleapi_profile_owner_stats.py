

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiProfileOwnerStats(UniversalBaseModel):
    """
    Stats pertaining to incoming edges and views, visible to the requester (with acls applied). Related to, but not equal to, com.google.focus.proto.Storage.UserVisibleStats.
    """

    incoming_any_circle_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="incomingAnyCircleCount"),
        pydantic.Field(
            alias="incomingAnyCircleCount",
            description="Replacement for deprecated follower_count. Comes from the EdgeSummary.",
        ),
    ] = None
    """
    Replacement for deprecated follower_count. Comes from the EdgeSummary.
    """

    view_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="viewCount"),
        pydantic.Field(alias="viewCount", description="Deprecated. This field is no longer populated by the server."),
    ] = None
    """
    Deprecated. This field is no longer populated by the server.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

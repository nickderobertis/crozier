

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class YoutubeCommentsApiCommentRestrictionIssuerChannelOwnerDetails(UniversalBaseModel):
    """
    Channel owner info details. Supports audit log functionality that shows creator activity.
    """

    external_channel_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="externalChannelId"), pydantic.Field(alias="externalChannelId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

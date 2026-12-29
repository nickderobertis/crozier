

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .reaction_type import ReactionType
from .user_response_dto import UserResponseDto


class ActivityResponseDto(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assetId"),
        pydantic.Field(alias="assetId", description="Asset ID (if activity is for an asset)"),
    ] = None
    """
    Asset ID (if activity is for an asset)
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comment text (for comment activities)
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    id: str = pydantic.Field()
    """
    Activity ID
    """

    type: ReactionType
    user: UserResponseDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

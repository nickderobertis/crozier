

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_common_formatting import SocialCommonFormatting
from .social_common_hashtag_data import SocialCommonHashtagData
from .social_common_link_data import SocialCommonLinkData
from .social_common_search_link_data import SocialCommonSearchLinkData
from .social_common_segment_type import SocialCommonSegmentType
from .social_common_user_mention_data import SocialCommonUserMentionData


class SocialCommonSegment(UniversalBaseModel):
    formatting: typing.Optional[SocialCommonFormatting] = pydantic.Field(default=None)
    """
    Formatting to be applied when rendering the Segment. For all segment types, this is the standard way of representing that the Segment should be rendered in bold, italics, etc.
    """

    hashtag_data: typing_extensions.Annotated[
        typing.Optional[SocialCommonHashtagData],
        FieldMetadata(alias="hashtagData"),
        pydantic.Field(alias="hashtagData", description="For HASHTAG type:"),
    ] = None
    """
    For HASHTAG type:
    """

    link_data: typing_extensions.Annotated[
        typing.Optional[SocialCommonLinkData],
        FieldMetadata(alias="linkData"),
        pydantic.Field(
            alias="linkData",
            description="Type-specific metadata. At most one of these should be populated, and the one that is populated should correspond to the type of the Segment. For LINK type:",
        ),
    ] = None
    """
    Type-specific metadata. At most one of these should be populated, and the one that is populated should correspond to the type of the Segment. For LINK type:
    """

    search_link_data: typing_extensions.Annotated[
        typing.Optional[SocialCommonSearchLinkData],
        FieldMetadata(alias="searchLinkData"),
        pydantic.Field(alias="searchLinkData", description="For SEARCH_LINK type:"),
    ] = None
    """
    For SEARCH_LINK type:
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text content of the Segment. As a general rule, this field should contain the actual text that should be rendered in the UI. Thus, for a hashtag, it should be "#Foo", and for a link, it should be the display text. Clients that do not understand a particular segment type may use this text, along with the Formatting info below, as a fallback for display. The field is not required -- if all relevant information is carried in other metadata fields and there is no need for a fallback, or it is not practical for a fallback to be provided for any other reason, the field may be left blank. A standard example would be a user reference being transmitted between server layers, where a gaia-ID representation may be sufficient and there is no need for a textual fallback. In such a case, it would be valid and useful - though not required - for servers to compute and populate a fallback on the serving path.
    """

    type: typing.Optional[SocialCommonSegmentType] = pydantic.Field(default=None)
    """
    Type of Segment.
    """

    user_mention_data: typing_extensions.Annotated[
        typing.Optional[SocialCommonUserMentionData],
        FieldMetadata(alias="userMentionData"),
        pydantic.Field(alias="userMentionData", description="For USER_MENTION type:"),
    ] = None
    """
    For USER_MENTION type:
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_backstage_super_vod_comment_info_version import YoutubeBackstageSuperVodCommentInfoVersion


class YoutubeBackstageSuperVodCommentInfo(UniversalBaseModel):
    """
    Contains information about comment that is posted through a Super Thanks purchase. Next ID: 7
    """

    currency_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currencyCode"),
        pydantic.Field(
            alias="currencyCode", description="Currency code the user uses to purchase this Super Thanks item."
        ),
    ] = None
    """
    Currency code the user uses to purchase this Super Thanks item.
    """

    entitlement_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entitlementId"),
        pydantic.Field(
            alias="entitlementId",
            description="The ID of the Super Thanks entitlement. It uniquely identifies a Super Thanks purchase. This field is deprecated in favor of transaction_id, see go/st-deprecate-ent-id.",
        ),
    ] = None
    """
    The ID of the Super Thanks entitlement. It uniquely identifies a Super Thanks purchase. This field is deprecated in favor of transaction_id, see go/st-deprecate-ent-id.
    """

    price_in_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="priceInMicros"),
        pydantic.Field(alias="priceInMicros", description="Price of Super Thanks item the user purchases in micros."),
    ] = None
    """
    Price of Super Thanks item the user purchases in micros.
    """

    super_vod_item_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="superVodItemId"),
        pydantic.Field(
            alias="superVodItemId", description="The Super Thanks item the user purchases, it represents price tier."
        ),
    ] = None
    """
    The Super Thanks item the user purchases, it represents price tier.
    """

    transaction_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transactionId"),
        pydantic.Field(
            alias="transactionId",
            description="The ID of the Super Thanks transaction. It uniquely identifies a Super Thanks purchase.",
        ),
    ] = None
    """
    The ID of the Super Thanks transaction. It uniquely identifies a Super Thanks purchase.
    """

    version: typing.Optional[YoutubeBackstageSuperVodCommentInfoVersion] = pydantic.Field(default=None)
    """
    Which version of experiment this Super Thanks comment is posted in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

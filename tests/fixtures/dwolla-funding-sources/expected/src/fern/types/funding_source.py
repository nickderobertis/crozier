

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .funding_source_bank_usage_type import FundingSourceBankUsageType
from .funding_source_card_details import FundingSourceCardDetails
from .funding_source_channels_item import FundingSourceChannelsItem
from .hal_link import HalLink


class FundingSource(UniversalBaseModel):
    links: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, HalLink]], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    id: typing.Optional[str] = None
    status: typing.Optional[str] = None
    type: typing.Optional[str] = None
    bank_account_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bankAccountType"), pydantic.Field(alias="bankAccountType")
    ] = None
    name: typing.Optional[str] = None
    created: typing.Optional[dt.datetime] = None
    removed: typing.Optional[bool] = None
    channels: typing.Optional[typing.List[FundingSourceChannelsItem]] = pydantic.Field(default=None)
    """
    Payment processing channels supported by this funding source
    """

    bank_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bankName"), pydantic.Field(alias="bankName")
    ] = None
    fingerprint: typing.Optional[str] = None
    bank_usage_type: typing_extensions.Annotated[
        typing.Optional[FundingSourceBankUsageType],
        FieldMetadata(alias="bankUsageType"),
        pydantic.Field(
            alias="bankUsageType",
            description="The usage type of the bank account. Indicates if this is a settlement account for card network processors.",
        ),
    ] = None
    """
    The usage type of the bank account. Indicates if this is a settlement account for card network processors.
    """

    card_details: typing_extensions.Annotated[
        typing.Optional[FundingSourceCardDetails],
        FieldMetadata(alias="cardDetails"),
        pydantic.Field(alias="cardDetails", description="Card-specific details. Only present when type is 'card'."),
    ] = None
    """
    Card-specific details. Only present when type is 'card'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

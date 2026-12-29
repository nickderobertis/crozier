

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeCreditorIndicatorsMerchantDetails(UniversalBaseModel):
    """
    Details of the Merchant involved in the transaction.
    Merchant Details are specified only for those merchant categories that are generally expected to originate retail financial transactions
    """

    merchant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MerchantId"),
        pydantic.Field(alias="MerchantId", description="MerchantId"),
    ] = None
    """
    MerchantId
    """

    merchant_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MerchantName"),
        pydantic.Field(alias="MerchantName", description="Name by which the merchant is known."),
    ] = None
    """
    Name by which the merchant is known.
    """

    merchant_sic_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MerchantSICCode"),
        pydantic.Field(
            alias="MerchantSICCode",
            description="SIC code stands for standard industrial classification (SIC) code.\nThis four digit-number identifies a very specific short descriptor of the type of business a company is engaged in.\nSIC can be obtained from the Chamber of Commerce.",
        ),
    ] = None
    """
    SIC code stands for standard industrial classification (SIC) code.
    This four digit-number identifies a very specific short descriptor of the type of business a company is engaged in.
    SIC can be obtained from the Chamber of Commerce.
    """

    merchant_category_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MerchantCategoryCode"),
        pydantic.Field(
            alias="MerchantCategoryCode",
            description='Category code values are used to enable the classification of merchants into specific categories based on the type of business, trade or services supplied.\nCategory code conforms to ISO 18245, related to the type of services or goods the merchant provides for the transaction."',
        ),
    ] = None
    """
    Category code values are used to enable the classification of merchants into specific categories based on the type of business, trade or services supplied.
    Category code conforms to ISO 18245, related to the type of services or goods the merchant provides for the transaction."
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

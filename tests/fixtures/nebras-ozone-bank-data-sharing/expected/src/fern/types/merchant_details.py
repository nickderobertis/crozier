

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MerchantDetails(UniversalBaseModel):
    """
    Details of the Merchant involved in the transaction.
    Merchant Details are specified only for those merchant categories that are generally expected to originate retail financial transactions
    """

    merchant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="merchantId"),
        pydantic.Field(alias="merchantId", description="Merchant Id"),
    ] = None
    """
    Merchant Id
    """

    merchant_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="merchantName"),
        pydantic.Field(alias="merchantName", description="Name by which the merchant is known."),
    ] = None
    """
    Name by which the merchant is known.
    """

    merchant_category_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="merchantCategoryCode"),
        pydantic.Field(
            alias="merchantCategoryCode",
            description="Category code values are used to enable the classification of merchants into specific categories based on the type of business, trade or services supplied.",
        ),
    ] = None
    """
    Category code values are used to enable the classification of merchants into specific categories based on the type of business, trade or services supplied.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

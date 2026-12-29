

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProductIdentifier(UniversalBaseModel):
    """
    Provides the details of a given product at the LFI
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier within the LFI for the product. Must be unique in the organisation.
    """

    product_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="productName"),
        pydantic.Field(alias="productName", description="Descriptive name for the product."),
    ] = None
    """
    Descriptive name for the product.
    """

    bundle_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bundleName"),
        pydantic.Field(
            alias="bundleName",
            description="Optional field to indicate if this account is part of a bundle that is providing additional benefit for to the customer",
        ),
    ] = None
    """
    Optional field to indicate if this account is part of a bundle that is providing additional benefit for to the customer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .supplier_relationships_products_links import SupplierRelationshipsProductsLinks


class SupplierRelationshipsProducts(UniversalBaseModel):
    """
    Products that are sold by this supplier
    """

    links: SupplierRelationshipsProductsLinks

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

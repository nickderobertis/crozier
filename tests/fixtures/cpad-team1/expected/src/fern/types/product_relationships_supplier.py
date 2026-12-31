

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_relationships_supplier_data import ProductRelationshipsSupplierData
from .product_relationships_supplier_links import ProductRelationshipsSupplierLinks


class ProductRelationshipsSupplier(UniversalBaseModel):
    """
    Product's supplier
    """

    links: typing.Optional[ProductRelationshipsSupplierLinks] = None
    data: typing.Optional[ProductRelationshipsSupplierData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

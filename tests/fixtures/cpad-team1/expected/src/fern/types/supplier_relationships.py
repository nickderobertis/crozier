

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .supplier_relationships_products import SupplierRelationshipsProducts
from .supplier_relationships_reviews import SupplierRelationshipsReviews
from .supplier_relationships_sales import SupplierRelationshipsSales
from .supplier_relationships_user import SupplierRelationshipsUser


class SupplierRelationships(UniversalBaseModel):
    """
    Related resources to this supplier resource
    """

    user: typing.Optional[SupplierRelationshipsUser] = pydantic.Field(default=None)
    """
    User resource
    """

    reviews: typing.Optional[SupplierRelationshipsReviews] = pydantic.Field(default=None)
    """
    Reviews to this Supplier's products
    """

    products: typing.Optional[SupplierRelationshipsProducts] = pydantic.Field(default=None)
    """
    Products that are sold by this supplier
    """

    sales: typing.Optional[SupplierRelationshipsSales] = pydantic.Field(default=None)
    """
    Supplier sales
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

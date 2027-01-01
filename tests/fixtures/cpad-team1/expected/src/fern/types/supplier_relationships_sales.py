

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .supplier_relationships_sales_links import SupplierRelationshipsSalesLinks


class SupplierRelationshipsSales(UniversalBaseModel):
    """
    Supplier sales
    """

    links: SupplierRelationshipsSalesLinks

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

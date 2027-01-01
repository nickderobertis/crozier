

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .supplier_attributes import SupplierAttributes
from .supplier_relationships import SupplierRelationships


class Supplier(UniversalBaseModel):
    """
    Supplier resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identifier (supplier's User id)
    
    This id is the same id for the owner user who created the supplier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: SupplierAttributes
    relationships: typing.Optional[SupplierRelationships] = pydantic.Field(default=None)
    """
    Related resources to this supplier resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

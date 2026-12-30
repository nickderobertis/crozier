

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NumberOrderItem(UniversalBaseModel):
    """
    Represents an order item of a particular order
    """

    fulfilled: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of fulfilled items, e.g. phone numbers, keywords
    """

    ordered: typing.Optional[int] = pydantic.Field(default=None)
    """
    A total number of items bought within a single order item
    """

    unit_cost: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unitCost"),
        pydantic.Field(alias="unitCost", description="A cost of unit"),
    ] = None
    """
    A cost of unit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

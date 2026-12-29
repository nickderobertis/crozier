

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Currencies(UniversalBaseModel):
    quantity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Quantity of the asset.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    USD value of the asset.
    """

    collateral_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="collateralValue"),
        pydantic.Field(alias="collateralValue", description="USD value of the asset usable for margin."),
    ] = None
    """
    USD value of the asset usable for margin.
    """

    available: typing.Optional[float] = pydantic.Field(default=None)
    """
    Quantity of asset available for trading.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

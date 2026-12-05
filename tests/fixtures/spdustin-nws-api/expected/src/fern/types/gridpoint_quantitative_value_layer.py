

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gridpoint_quantitative_value_layer_values_item import GridpointQuantitativeValueLayerValuesItem
from .unit_of_measure import UnitOfMeasure


class GridpointQuantitativeValueLayer(UniversalBaseModel):
    """
    A gridpoint layer consisting of quantitative values (numeric values with associated units of measure).
    """

    uom: typing.Optional[UnitOfMeasure] = None
    values: typing.List[GridpointQuantitativeValueLayerValuesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fixed_point_spec_model_key import FixedPointSpecModelKey
from .fixed_point_spec_spec_id import FixedPointSpecSpecId
from .table_spec import TableSpec
from .word_format import WordFormat


class FixedPointSpec(UniversalBaseModel):
    """
    Every format and rule of the GRU fixed-point reference. Changing any of them is a new spec id.
    """

    accumulator_bits: typing.Optional[int] = None
    h: typing.Optional[WordFormat] = None
    model_key: typing.Optional[FixedPointSpecModelKey] = None
    nonlinearity: typing.Optional[str] = None
    pre: typing.Optional[WordFormat] = None
    rounding: typing.Optional[str] = None
    saturation: typing.Optional[str] = None
    sigmoid: typing.Optional[TableSpec] = None
    spec_id: typing.Optional[FixedPointSpecSpecId] = None
    tanh: typing.Optional[TableSpec] = None
    weight_bits: typing.Optional[int] = None
    x: typing.Optional[WordFormat] = None
    y: typing.Optional[WordFormat] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

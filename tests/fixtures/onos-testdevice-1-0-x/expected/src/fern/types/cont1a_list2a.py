

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Cont1AList2A(UniversalBaseModel):
    """
    A simple list of configuration items (single)
    """

    name: str = pydantic.Field()
    """
    The list is keyed by name
    """

    range_max: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="range-max"),
        pydantic.Field(alias="range-max", description="A max value for the range"),
    ] = None
    """
    A max value for the range
    """

    range_min: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="range-min"),
        pydantic.Field(alias="range-min", description="A simple range to test rules in YANG. Min must be <= max"),
    ]
    """
    A simple range to test rules in YANG. Min must be <= max
    """

    ref2d: typing.Optional[int] = pydantic.Field(default=None)
    """
    A reference to leaf2d in the 2a container
    """

    tx_power: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tx-power"),
        pydantic.Field(alias="tx-power", description="Transmit power"),
    ] = None
    """
    Transmit power
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VehicleFuelChoiceGasolineCase(UniversalBaseModel):
    """
    Gasoline/Petrol case
    """

    max_percent_ethanol: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max-percent-ethanol"),
        pydantic.Field(
            alias="max-percent-ethanol", description="The max percentage ethanol the engine can accept. e.g. E85 = 85%"
        ),
    ] = None
    """
    The max percentage ethanol the engine can accept. e.g. E85 = 85%
    """

    octane_min: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="octane-min"),
        pydantic.Field(alias="octane-min", description="Minimum AKI Octane Rating"),
    ] = None
    """
    Minimum AKI Octane Rating
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

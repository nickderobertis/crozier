

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HealthLeakTestsItemResults(UniversalBaseModel):
    """
    Test results.
    """

    leak_pressure: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="leakPressure"),
        pydantic.Field(alias="leakPressure", description="Pressure at the test end in millibars."),
    ] = None
    """
    Pressure at the test end in millibars.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

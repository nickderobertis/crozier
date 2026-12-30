

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .sub_component_info import SubComponentInfo


class BathInfo(SubComponentInfo):
    """
    Heathing Bath information. Only present if a heating bath is attached
    """

    hours_over190c: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="hoursOver190C"),
        pydantic.Field(alias="hoursOver190C", description="Number of operating hours above 190°C"),
    ] = None
    """
    Number of operating hours above 190°C
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .sub_component_info import SubComponentInfo


class ChillerInfo(SubComponentInfo):
    """
    Chiller information. Only present if a chiller is attached.
    """

    anti_cooling_loops: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="antiCoolingLoops"),
        pydantic.Field(alias="antiCoolingLoops", description="Number of cycles where the chiller is heating."),
    ] = None
    """
    Number of cycles where the chiller is heating.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

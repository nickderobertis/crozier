

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .sub_component_info import SubComponentInfo


class RotavaporInfo(SubComponentInfo):
    """
    Rotavapor information. Only present if a Rotavapor is attached.
    """

    rotation_hours: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rotationHours"),
        pydantic.Field(alias="rotationHours", description="Total number of hours rotating."),
    ] = None
    """
    Total number of hours rotating.
    """

    lift_moves: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="liftMoves"),
        pydantic.Field(alias="liftMoves", description="Total number of lift moves."),
    ] = None
    """
    Total number of lift moves.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

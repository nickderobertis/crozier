

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .move_function_generic_type_params import MoveFunctionGenericTypeParams
from .move_function_visibility import MoveFunctionVisibility
from .move_type_id import MoveTypeId


class MoveFunction(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Move function name
    """

    visibility: MoveFunctionVisibility
    generic_type_params: typing.List[MoveFunctionGenericTypeParams]
    params: typing.List[MoveTypeId]
    return_: typing_extensions.Annotated[
        typing.List[MoveTypeId], FieldMetadata(alias="return"), pydantic.Field(alias="return")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

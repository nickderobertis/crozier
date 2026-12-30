

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .double_operator_options import DoubleOperatorOptions


class DoublePropertyOptions(UniversalBaseModel):
    """
    The options for double properties.
    """

    operator_options: typing_extensions.Annotated[
        typing.Optional[DoubleOperatorOptions],
        FieldMetadata(alias="operatorOptions"),
        pydantic.Field(
            alias="operatorOptions", description="If set, describes how the double should be used as a search operator."
        ),
    ] = None
    """
    If set, describes how the double should be used as a search operator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

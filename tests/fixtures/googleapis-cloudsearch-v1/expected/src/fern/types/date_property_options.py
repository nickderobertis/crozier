

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date_operator_options import DateOperatorOptions


class DatePropertyOptions(UniversalBaseModel):
    """
    The options for date properties.
    """

    operator_options: typing_extensions.Annotated[
        typing.Optional[DateOperatorOptions],
        FieldMetadata(alias="operatorOptions"),
        pydantic.Field(
            alias="operatorOptions", description="If set, describes how the date should be used as a search operator."
        ),
    ] = None
    """
    If set, describes how the date should be used as a search operator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

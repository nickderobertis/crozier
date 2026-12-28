

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RangeAttributeConstraintData(UniversalBaseModel):
    from_: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="from"),
        pydantic.Field(alias="from", description="Start of the range for validation"),
    ] = None
    """
    Start of the range for validation
    """

    to: typing.Optional[int] = pydantic.Field(default=None)
    """
    End of the range for validation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

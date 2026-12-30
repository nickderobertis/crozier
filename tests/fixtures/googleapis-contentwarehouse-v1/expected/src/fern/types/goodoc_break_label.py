

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocBreakLabel(UniversalBaseModel):
    """
    Break label
    """

    break_label_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="BreakLabelType"), pydantic.Field(alias="BreakLabelType")
    ] = None
    is_prefix: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPrefix"),
        pydantic.Field(alias="isPrefix", description="True if break prepends the element"),
    ] = None
    """
    True if break prepends the element
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

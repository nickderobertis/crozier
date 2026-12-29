

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MultiscalePointerSpan(UniversalBaseModel):
    """
    Pointer to a contiguous range of nodes in a target scale. `pointer.Span` fields should be annotated with a `(pointer.to)` annotation, indicating what scale they point at.
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    The exclusive end index for the span of nodes that this pointer points to -- i.e., one plus the index of the last node in the span. Must be greater than or equal to `start`. If equal to `start`, then the target span is empty.
    """

    start: typing.Optional[int] = pydantic.Field(default=None)
    """
    The inclusive start index for the span of nodes that this pointer points to -- i.e., the index of the first node in the span.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

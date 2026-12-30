

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CopleySubreferenceResolution(UniversalBaseModel):
    """
    Represents a resolution that may be part of a larger compound reference. For example, "my brother's birthday" will have a subreference that may have resolutions for "my brother".
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Can be used with PKG Service for looking up metadata about this entity at fulfillment/GenX time.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the entity represented by this resolution.
    """

    resolution_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="resolutionScore"),
        pydantic.Field(
            alias="resolutionScore",
            description="A resolution score of 0 indicates that it did not resolve to a real entity.",
        ),
    ] = None
    """
    A resolution score of 0 indicates that it did not resolve to a real entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

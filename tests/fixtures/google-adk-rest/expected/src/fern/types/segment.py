

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Segment(UniversalBaseModel):
    """
    Segment of the content this support belongs to.
    """

    start_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startIndex"),
        pydantic.Field(
            alias="startIndex",
            description="Output only. Start index in the given Part, measured in bytes.\n\n      Offset from the start of the Part, inclusive, starting at zero.",
        ),
    ] = None
    """
    Output only. Start index in the given Part, measured in bytes.
    
          Offset from the start of the Part, inclusive, starting at zero.
    """

    end_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endIndex"),
        pydantic.Field(
            alias="endIndex",
            description="Output only. End index in the given Part, measured in bytes.\n\n      Offset from the start of the Part, exclusive, starting at zero.",
        ),
    ] = None
    """
    Output only. End index in the given Part, measured in bytes.
    
          Offset from the start of the Part, exclusive, starting at zero.
    """

    part_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="partIndex"),
        pydantic.Field(
            alias="partIndex",
            description="Output only. The index of a Part object within its parent\n      Content object.",
        ),
    ] = None
    """
    Output only. The index of a Part object within its parent
          Content object.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Output only. The text corresponding to the segment from the
          response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

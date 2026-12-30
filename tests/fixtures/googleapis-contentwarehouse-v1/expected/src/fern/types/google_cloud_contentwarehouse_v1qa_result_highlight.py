

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1QaResultHighlight(UniversalBaseModel):
    """
    A text span in the search text snippet that represents a highlighted section (answer context, highly relevant sentence, etc.).
    """

    end_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endIndex"),
        pydantic.Field(alias="endIndex", description="End index of the highlight, exclusive."),
    ] = None
    """
    End index of the highlight, exclusive.
    """

    start_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startIndex"),
        pydantic.Field(alias="startIndex", description="Start index of the highlight."),
    ] = None
    """
    Start index of the highlight.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

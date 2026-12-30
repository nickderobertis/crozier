

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityPreviewSnippetBrainFeatures(UniversalBaseModel):
    """
    Snippet brain scores.
    """

    is_snippet_brain_bolding_triggered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSnippetBrainBoldingTriggered"),
        pydantic.Field(alias="isSnippetBrainBoldingTriggered", description="Is the bolding triggered."),
    ] = None
    """
    Is the bolding triggered.
    """

    model_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="modelScore"),
        pydantic.Field(alias="modelScore", description="The score by SnippetBrain model."),
    ] = None
    """
    The score by SnippetBrain model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

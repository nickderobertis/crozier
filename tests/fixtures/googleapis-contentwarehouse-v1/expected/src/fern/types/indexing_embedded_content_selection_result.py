

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_embedded_content_selection_result_render_effort import IndexingEmbeddedContentSelectionResultRenderEffort
from .indexing_embedded_content_selection_result_selector_id import IndexingEmbeddedContentSelectionResultSelectorId


class IndexingEmbeddedContentSelectionResult(UniversalBaseModel):
    """
    Output that indicates a url should be in our corpus.
    """

    render_effort: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentSelectionResultRenderEffort],
        FieldMetadata(alias="renderEffort"),
        pydantic.Field(alias="renderEffort"),
    ] = None
    selector_id: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentSelectionResultSelectorId],
        FieldMetadata(alias="selectorId"),
        pydantic.Field(alias="selectorId", description="Indicate which selector has made the decision."),
    ] = None
    """
    Indicate which selector has made the decision.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

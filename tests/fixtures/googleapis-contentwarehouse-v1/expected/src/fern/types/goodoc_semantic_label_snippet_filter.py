

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocSemanticLabelSnippetFilter(UniversalBaseModel):
    """
    Recording the output of the snippet filter. We run through a series of snippet filters and store all the conditions that this article passed. A condition is denoted by the "badword_fraction_allowed" in a running window of size - "window_size". If ARTICLE_SNIPPET_NOT_CLEAN annotation is set, this group has 0 items. It can be a part of article logicalentity, but keeping it here for consistency and coherence as SemanticLabel holds all other article metadata.
    """

    badword_fraction: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="badwordFraction"), pydantic.Field(alias="badwordFraction")
    ] = None
    window_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="windowSize"), pydantic.Field(alias="windowSize")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

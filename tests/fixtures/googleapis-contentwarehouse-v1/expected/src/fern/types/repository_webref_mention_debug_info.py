

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefMentionDebugInfo(UniversalBaseModel):
    clean_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cleanText"),
        pydantic.Field(
            alias="cleanText",
            description="A clean version of text. This is mostly used for compatibility with other Goldmine annotators.",
        ),
    ] = None
    """
    A clean version of text. This is mostly used for compatibility with other Goldmine annotators.
    """

    info_string: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="infoString"),
        pydantic.Field(alias="infoString", description="Optional debug information."),
    ] = None
    """
    Optional debug information.
    """

    snippet: typing.Optional[str] = pydantic.Field(default=None)
    """
    A snippet of the parsed text (html tags removed) in the page around this mention. Useful for human evaluation of the quality of the annotations. Outputted by WebrefAnnotator if --webref_output_mention_snippet_size is set to a value greater than 0.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Original UTF-8 document text occurring in the range [begin, end).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

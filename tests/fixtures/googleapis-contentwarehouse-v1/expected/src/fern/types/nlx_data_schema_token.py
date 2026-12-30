

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .multiscale_pointer_index import MultiscalePointerIndex
from .multiscale_pointer_span import MultiscalePointerSpan
from .nlx_data_schema_token_dependency_edge import NlxDataSchemaTokenDependencyEdge


class NlxDataSchemaToken(UniversalBaseModel):
    """
    A word, punctuation mark, or other small piece of text.
    """

    bytes: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The bytes in this token.
    """

    characters: typing.Optional[MultiscalePointerSpan] = pydantic.Field(default=None)
    """
    The characters in this token.
    """

    dependency: typing.Optional[NlxDataSchemaTokenDependencyEdge] = pydantic.Field(default=None)
    """
    DEPRECATED: PLEASE USE dependency_head AND dependency_label FIELDS. One edge of the dependency parse.
    """

    dependency_head: typing_extensions.Annotated[
        typing.Optional[MultiscalePointerIndex],
        FieldMetadata(alias="dependencyHead"),
        pydantic.Field(
            alias="dependencyHead",
            description="The head of this token. By default, the root of the sentence is its own head; it should also have deprel as 'root'.",
        ),
    ] = None
    """
    The head of this token. By default, the root of the sentence is its own head; it should also have deprel as 'root'.
    """

    dependency_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dependencyLabel"),
        pydantic.Field(
            alias="dependencyLabel",
            description="Relation label for this dependency. Generally this should be using the Universal Dependencies label format, using fine-grained labels like nsubj:pass.",
        ),
    ] = None
    """
    Relation label for this dependency. Generally this should be using the Universal Dependencies label format, using fine-grained labels like nsubj:pass.
    """

    document: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The document that contains this token.
    """

    paragraph: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The paragraph that contains this token.
    """

    pos: typing.Optional[str] = pydantic.Field(default=None)
    """
    Coarse part-of-speech tag.
    """

    sentence: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The sentence that contains this token.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of this token. Must contain valid UTF-8.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

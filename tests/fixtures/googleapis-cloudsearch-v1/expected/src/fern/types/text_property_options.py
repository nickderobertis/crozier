

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .retrieval_importance import RetrievalImportance
from .text_operator_options import TextOperatorOptions


class TextPropertyOptions(UniversalBaseModel):
    """
    The options for text properties.
    """

    operator_options: typing_extensions.Annotated[
        typing.Optional[TextOperatorOptions],
        FieldMetadata(alias="operatorOptions"),
        pydantic.Field(
            alias="operatorOptions",
            description="If set, describes how the property should be used as a search operator.",
        ),
    ] = None
    """
    If set, describes how the property should be used as a search operator.
    """

    retrieval_importance: typing_extensions.Annotated[
        typing.Optional[RetrievalImportance],
        FieldMetadata(alias="retrievalImportance"),
        pydantic.Field(
            alias="retrievalImportance",
            description="Indicates the search quality importance of the tokens within the field when used for retrieval.",
        ),
    ] = None
    """
    Indicates the search quality importance of the tokens within the field when used for retrieval.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

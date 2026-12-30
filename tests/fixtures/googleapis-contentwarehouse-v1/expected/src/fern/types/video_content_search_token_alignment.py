

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchTokenAlignment(UniversalBaseModel):
    """
    Token by token mapping between hypothesis text and reference text.
    """

    hypothesis_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="hypothesisIndex"),
        pydantic.Field(alias="hypothesisIndex", description="Index of the token in hypothesis text."),
    ] = None
    """
    Index of the token in hypothesis text.
    """

    hypothesis_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hypothesisToken"),
        pydantic.Field(alias="hypothesisToken", description="Token in hypothesis."),
    ] = None
    """
    Token in hypothesis.
    """

    reference_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="referenceIndex"),
        pydantic.Field(alias="referenceIndex", description="Index of the word in reference."),
    ] = None
    """
    Index of the word in reference.
    """

    reference_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="referenceToken"),
        pydantic.Field(alias="referenceToken", description="Token in label."),
    ] = None
    """
    Token in label.
    """

    token_is_matched: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="tokenIsMatched"),
        pydantic.Field(alias="tokenIsMatched", description="Whether it's a perfect match."),
    ] = None
    """
    Whether it's a perfect match.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

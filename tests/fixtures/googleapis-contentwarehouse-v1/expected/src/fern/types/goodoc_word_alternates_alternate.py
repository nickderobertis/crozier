

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class GoodocWordAlternatesAlternate(UniversalBaseModel):
    """
    An alternate word provided by another OCR engine, used for OCR Correction. This iteration only supports simple substitution errors (exhanging one word for another), but with minor modifications (e.g. adding a word count for each alternate), it could support repairing word segmentation and text detection errors.
    """

    ocr_engine_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OcrEngineId"),
        pydantic.Field(alias="OcrEngineId", description="See Document.Header"),
    ] = None
    """
    See Document.Header
    """

    ocr_engine_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OcrEngineVersion"),
        pydantic.Field(alias="OcrEngineVersion", description="See Document.Header"),
    ] = None
    """
    See Document.Header
    """

    word: typing_extensions.Annotated[
        typing.Optional["GoodocWord"],
        FieldMetadata(alias="Word"),
        pydantic.Field(
            alias="Word",
            description="In order to compile, this recursive message needs to be optional, even though it's within an optional group.",
        ),
    ] = None
    """
    In order to compile, this recursive message needs to be optional, even though it's within an optional group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .goodoc_word import GoodocWord
from .goodoc_word_alternates import GoodocWordAlternates

update_forward_refs(GoodocWordAlternatesAlternate, GoodocWord=GoodocWord, GoodocWordAlternates=GoodocWordAlternates)

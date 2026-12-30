

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class GoodocWordAlternates(UniversalBaseModel):
    """
    Alternate OCR words for Ptolemy OCR Correction. This is the output of the Ptolemy error estimator. See http://go/Ptolemy.
    """

    error_probability: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ErrorProbability"),
        pydantic.Field(
            alias="ErrorProbability",
            description="The probability that the main OCR engine (Abbyy) string is incorrect; range is 0 (definitely correct) to 100 (definitely incorrect).",
        ),
    ] = None
    """
    The probability that the main OCR engine (Abbyy) string is incorrect; range is 0 (definitely correct) to 100 (definitely incorrect).
    """

    alternate: typing.Optional[typing.List["GoodocWordAlternatesAlternate"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .goodoc_word import GoodocWord
from .goodoc_word_alternates_alternate import GoodocWordAlternatesAlternate

update_forward_refs(
    GoodocWordAlternates, GoodocWord=GoodocWord, GoodocWordAlternatesAlternate=GoodocWordAlternatesAlternate
)

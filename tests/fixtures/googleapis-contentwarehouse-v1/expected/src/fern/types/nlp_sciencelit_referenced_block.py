

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_sciencelit_tokenized_text import NlpSciencelitTokenizedText


class NlpSciencelitReferencedBlock(UniversalBaseModel):
    """
    Data associate with the ReferencesBlock. Next available ID: 5
    """

    caption: typing.Optional[NlpSciencelitTokenizedText] = pydantic.Field(default=None)
    """
    Caption tokens - all text in the caption other than the block.
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reference used from the text to point to this figure.
    """

    title: typing.Optional[NlpSciencelitTokenizedText] = pydantic.Field(default=None)
    """
    Title tokens - these come from a block within a caption.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of figure (table, figure, etc.).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

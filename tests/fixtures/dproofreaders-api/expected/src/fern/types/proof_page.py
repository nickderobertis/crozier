

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proof_page_language_direction import ProofPageLanguageDirection


class ProofPage(UniversalBaseModel):
    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The page text. If page state is 'out' from OCR or previous round, else from current round
    """

    pagestate: typing.Optional[str] = pydantic.Field(default=None)
    """
    The page state, for checking continuity. Either out or temp
    """

    saved: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if the page state is 'temp'
    """

    pagename: typing.Optional[str] = pydantic.Field(default=None)
    """
    The filename of the page with extension
    """

    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the image of the page
    """

    language_direction: typing.Optional[ProofPageLanguageDirection] = pydantic.Field(default=None)
    """
    left-to-right or right-to-left
    """

    pagenum: typing.Optional[str] = pydantic.Field(default=None)
    """
    Page "number" without extension
    """

    round_info: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Array of names of proofreaders in earlier rounds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

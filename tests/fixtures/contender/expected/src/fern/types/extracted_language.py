

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExtractedLanguage(UniversalBaseModel):
    """
    A spoken/written language the document states, with fluency when given. Small +
    low-optionality (one optional scalar) so folding it into the qualifications Extractor call
    doesn't blow the structured-output grammar budget (see agents/extractor.py).
    """

    evidence: typing.Optional[str] = None
    fluency: typing.Optional[str] = None
    language: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

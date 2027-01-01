

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_layout_signals import AtsLayoutSignals


class AtsExtractResponseData(UniversalBaseModel):
    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Plain text extracted from the uploaded PDF, DOCX, TXT, Markdown, or JSON resume file (max ~50,000 characters).
    """

    layout: typing.Optional[AtsLayoutSignals] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

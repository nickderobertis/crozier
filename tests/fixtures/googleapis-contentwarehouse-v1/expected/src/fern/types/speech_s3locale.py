

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpeechS3Locale(UniversalBaseModel):
    format: typing.Optional[int] = pydantic.Field(default=None)
    """
    The format of the string in "locale". Should be one of LocaleFormat.
    """

    locale: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

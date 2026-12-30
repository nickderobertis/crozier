

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LinguaLanguageDetectionRawResponse(UniversalBaseModel):
    input: typing.Optional[typing.Dict[str, typing.Optional[float]]] = None
    output: typing.Dict[str, float]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

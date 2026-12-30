

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KnowledgeAnswersIntentQuerySignalComputationFallbackIntent(UniversalBaseModel):
    """
    A message representing an intent to use for intent scoring if the root intent is invalid.
    """

    intent: typing.Optional[str] = pydantic.Field(default=None)
    """
    The intent name of the fallback intent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

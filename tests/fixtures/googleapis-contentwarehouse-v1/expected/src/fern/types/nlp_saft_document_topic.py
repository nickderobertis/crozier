

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlpSaftDocumentTopic(UniversalBaseModel):
    """
    Document topic(s).
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Topic name or identifier.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Topic score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

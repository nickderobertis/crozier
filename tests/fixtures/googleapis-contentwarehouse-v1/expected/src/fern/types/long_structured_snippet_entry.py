

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LongStructuredSnippetEntry(UniversalBaseModel):
    header: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this a header or normal paragraph?
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of the header or paragraph.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

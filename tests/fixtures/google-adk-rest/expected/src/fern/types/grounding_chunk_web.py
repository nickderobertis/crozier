

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GroundingChunkWeb(UniversalBaseModel):
    """
    A `Web` chunk is a piece of evidence that comes from a web page.

    It contains the URI of the web page, the title of the page, and the domain of
    the page. This is used to provide the user with a link to the source of the
    information.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The domain of the web page that contains the evidence. This can be used to filter out low-quality sources. This field is not supported in Gemini API.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the web page that contains the evidence.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URI of the web page that contains the evidence.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MarkdownResultPage(UniversalBaseModel):
    page_number: int = pydantic.Field()
    """
    Page number of the document
    """

    markdown: str = pydantic.Field()
    """
    Markdown content of the page
    """

    success: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Success indicator
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

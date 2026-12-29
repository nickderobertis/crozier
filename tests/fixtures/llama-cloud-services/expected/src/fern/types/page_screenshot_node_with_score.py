

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .page_screenshot_metadata import PageScreenshotMetadata


class PageScreenshotNodeWithScore(UniversalBaseModel):
    """
    Page screenshot metadata with score
    """

    node: PageScreenshotMetadata
    score: float = pydantic.Field()
    """
    The score of the screenshot node
    """

    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

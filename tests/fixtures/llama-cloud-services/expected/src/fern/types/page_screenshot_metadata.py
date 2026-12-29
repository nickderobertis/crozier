

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PageScreenshotMetadata(UniversalBaseModel):
    page_index: int = pydantic.Field()
    """
    The index of the page for which the screenshot is taken (0-indexed)
    """

    file_id: str = pydantic.Field()
    """
    The ID of the file that the page screenshot was taken from
    """

    image_size: int = pydantic.Field()
    """
    The size of the image in bytes
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Metadata for the screenshot
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

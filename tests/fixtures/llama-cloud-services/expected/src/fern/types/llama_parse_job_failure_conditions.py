

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseJobFailureConditions(UniversalBaseModel):
    allowed_page_failure_ratio: typing.Optional[float] = pydantic.Field(default=None)
    """
    Maximum ratio of pages allowed to fail (0-1)
    """

    fail_on_image_extraction_error: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Fail job if image extraction encounters errors
    """

    fail_on_image_ocr_error: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Fail job if image OCR encounters errors
    """

    fail_on_markdown_reconstruction_error: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Fail job if markdown reconstruction encounters errors
    """

    fail_on_buggy_font: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Fail job if buggy fonts are detected
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

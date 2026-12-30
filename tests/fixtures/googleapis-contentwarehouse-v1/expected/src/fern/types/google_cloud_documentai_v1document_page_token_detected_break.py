

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_documentai_v1document_page_token_detected_break_type import (
    GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType,
)


class GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreak(UniversalBaseModel):
    """
    Detected break at the end of a Token.
    """

    type: typing.Optional[GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType] = pydantic.Field(default=None)
    """
    Detected break type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

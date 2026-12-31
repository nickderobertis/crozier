

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .support_inquiry_update_validation_error_details_item import SupportInquiryUpdateValidationErrorDetailsItem


class SupportInquiryUpdateValidationError(UniversalBaseModel):
    error: str
    details: typing.List[SupportInquiryUpdateValidationErrorDetailsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

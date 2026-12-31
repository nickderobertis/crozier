

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_quota_summary import AtsQuotaSummary
from .ats_report import AtsReport


class AtsCheckResponseData(UniversalBaseModel):
    report: typing.Optional[AtsReport] = None
    ai: typing.Optional[typing.Any] = None
    credits_spent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="creditsSpent"), pydantic.Field(alias="creditsSpent")
    ] = None
    quota: typing.Optional[AtsQuotaSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

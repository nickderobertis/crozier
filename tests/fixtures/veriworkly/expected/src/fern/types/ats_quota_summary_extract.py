

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AtsQuotaSummaryExtract(UniversalBaseModel):
    """
    Separate budget for resume file uploads (POST /ats/extract) — does not share the scan quota above.
    """

    limit: typing.Optional[int] = None
    used: typing.Optional[int] = None
    remaining: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

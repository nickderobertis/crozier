

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VerificationSummary(UniversalBaseModel):
    total_resources: typing.Optional[int] = None
    matched: typing.Optional[int] = None
    mismatched: typing.Optional[int] = None
    missing_in_destination: typing.Optional[int] = None
    fetch_errors: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

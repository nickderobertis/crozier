

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_pre2025data_request_attributes import DeclarationPre2025DataRequestAttributes
from .declaration_pre2025data_request_type import DeclarationPre2025DataRequestType


class DeclarationPre2025DataRequest(UniversalBaseModel):
    """
    A participant declaration data request for participants in cohort 2024 and previous years
    """

    type: typing.Optional[DeclarationPre2025DataRequestType] = None
    attributes: typing.Optional[DeclarationPre2025DataRequestAttributes] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

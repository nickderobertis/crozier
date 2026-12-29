

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_post2024mentor_data_request_attributes import DeclarationPost2024MentorDataRequestAttributes
from .declaration_post2024mentor_data_request_type import DeclarationPost2024MentorDataRequestType


class DeclarationPost2024MentorDataRequest(UniversalBaseModel):
    """
    A participant declaration data request for mentor participants from cohort 2025 onwards
    """

    type: typing.Optional[DeclarationPost2024MentorDataRequestType] = None
    attributes: typing.Optional[DeclarationPost2024MentorDataRequestAttributes] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

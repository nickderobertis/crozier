

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .enrollment_response_data import EnrollmentResponseData


class EnrollmentResponse(UniversalBaseModel):
    """
    Enhanced enrollment response with state machine status fields
    """

    data: typing.Optional[EnrollmentResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

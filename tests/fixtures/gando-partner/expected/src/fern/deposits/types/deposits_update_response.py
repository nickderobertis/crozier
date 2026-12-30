

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deposits_update_response_data import DepositsUpdateResponseData


class DepositsUpdateResponse(UniversalBaseModel):
    success: bool = pydantic.Field()
    """
    Always `true` for successful responses
    """

    data: DepositsUpdateResponseData
    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional human-readable message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

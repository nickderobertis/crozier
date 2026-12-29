

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .read_auth_method_response_data import ReadAuthMethodResponseData


class ReadAuthMethodResponse(UniversalBaseModel):
    request_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    the id of the request associated with this response
    """

    data: ReadAuthMethodResponseData
    mount_type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

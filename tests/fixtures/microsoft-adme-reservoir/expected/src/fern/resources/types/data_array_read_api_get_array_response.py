

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .data_array_read_api_get_array_response_data import DataArrayReadApiGetArrayResponseData
from .data_array_read_api_get_array_response_uid import DataArrayReadApiGetArrayResponseUid


class DataArrayReadApiGetArrayResponse(UniversalBaseModel):
    data: typing.Optional[DataArrayReadApiGetArrayResponseData] = pydantic.Field(default=None)
    """
    Array content
    """

    uid: DataArrayReadApiGetArrayResponseUid = pydantic.Field()
    """
    Array identifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

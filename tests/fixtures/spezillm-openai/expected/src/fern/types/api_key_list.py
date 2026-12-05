

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_api_key import AdminApiKey


class ApiKeyList(UniversalBaseModel):
    object: typing.Optional[str] = None
    data: typing.Optional[typing.List[AdminApiKey]] = None
    has_more: typing.Optional[bool] = None
    first_id: typing.Optional[str] = None
    last_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

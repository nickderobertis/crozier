

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EndpointDataModel(UniversalBaseModel):
    id: str
    name: str
    connector_type: str
    uri: str
    token: str
    max_calls_per_second: int
    max_concurrency: int
    params: typing.Dict[str, typing.Any]
    created_date: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

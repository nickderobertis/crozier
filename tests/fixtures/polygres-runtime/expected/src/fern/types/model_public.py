

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelPublic(UniversalBaseModel):
    default_dimensions: int
    dimensions: typing.List[int]
    enabled: bool
    id: str
    max_input_tokens: int
    microcredits_per_token: str
    model: str
    name: str
    price_version: str
    provider: str
    query_settings: typing.Optional[typing.Dict[str, typing.Any]] = None
    revision: str
    source_settings: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

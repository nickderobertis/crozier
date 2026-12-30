

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelUsage(UniversalBaseModel):
    additional_microcredits: str
    included_microcredits: str
    input_tokens: int
    microcredits_per_token: str
    model_id: str
    name: str
    price_version: str
    usage_microcredits: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

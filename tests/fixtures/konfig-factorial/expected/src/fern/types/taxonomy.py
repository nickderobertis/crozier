

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Taxonomy(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    archived: typing.Optional[bool] = None
    default: typing.Optional[bool] = None
    legal_entity_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

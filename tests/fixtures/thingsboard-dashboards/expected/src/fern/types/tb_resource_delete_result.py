

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .entity_info import EntityInfo


class TbResourceDeleteResult(UniversalBaseModel):
    success: typing.Optional[bool] = None
    references: typing.Optional[typing.Dict[str, typing.List[EntityInfo]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kitdef_v1kit_def import KitdefV1KitDef


class KitdefV1ListKitsResponse(UniversalBaseModel):
    kits: typing.Optional[typing.List[KitdefV1KitDef]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

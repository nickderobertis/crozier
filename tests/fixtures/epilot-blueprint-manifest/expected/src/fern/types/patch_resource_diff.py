

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .patch_field_diff import PatchFieldDiff


class PatchResourceDiff(UniversalBaseModel):
    type: typing.Optional[str] = None
    source_id: typing.Optional[str] = None
    address: typing.Optional[str] = None
    name: typing.Optional[str] = None
    changes: typing.Optional[typing.List[PatchFieldDiff]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .patch_field_diff_op import PatchFieldDiffOp


class PatchFieldDiff(UniversalBaseModel):
    path: typing.Optional[str] = None
    op: typing.Optional[PatchFieldDiffOp] = None
    baseline_value: typing.Optional[typing.Any] = None
    current_value: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

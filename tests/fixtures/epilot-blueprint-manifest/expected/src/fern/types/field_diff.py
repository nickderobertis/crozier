

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .field_diff_diff_type import FieldDiffDiffType


class FieldDiff(UniversalBaseModel):
    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON path to the differing field (e.g. "steps[2].name")
    """

    source_value: typing.Optional[typing.Any] = None
    destination_value: typing.Optional[typing.Any] = None
    diff_type: typing.Optional[FieldDiffDiffType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

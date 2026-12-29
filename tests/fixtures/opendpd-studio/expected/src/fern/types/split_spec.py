

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .split_spec_method import SplitSpecMethod


class SplitSpec(UniversalBaseModel):
    """
    Contiguous train/val/test split performed *before* framing, with an
    optional guard band so overlapping frames never straddle a boundary.
    """

    boundaries: typing.Optional[typing.Dict[str, typing.Optional[typing.List[typing.Any]]]] = None
    guard_samples: typing.Optional[int] = None
    method: typing.Optional[SplitSpecMethod] = None
    ratios: typing.Dict[str, float]
    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

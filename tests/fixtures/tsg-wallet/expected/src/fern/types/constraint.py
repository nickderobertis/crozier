

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .constraint_limit_disclosure import ConstraintLimitDisclosure
from .field import Field


class Constraint(UniversalBaseModel):
    fields: typing.Optional[typing.List[Field]] = None
    limit_disclosure: typing.Optional[ConstraintLimitDisclosure] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Constraint)

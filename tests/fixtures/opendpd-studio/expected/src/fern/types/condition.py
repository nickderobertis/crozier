

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition_role import ConditionRole
from .condition_values_value import ConditionValuesValue


class Condition(UniversalBaseModel):
    """
    One operating condition = one registered dataset from its own capture.
    """

    capture_batch: str
    condition_id: str
    dataset_id: str
    notes: typing.Optional[str] = None
    role: ConditionRole
    values: typing.Optional[typing.Dict[str, ConditionValuesValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

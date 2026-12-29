

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .throttle_condition_type import ThrottleConditionType


class ThrottleCondition(UniversalBaseModel):
    """
    Throttling Conditions
    """

    invert_condition: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="invertCondition"), pydantic.Field(alias="invertCondition")
    ] = None
    type: ThrottleConditionType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

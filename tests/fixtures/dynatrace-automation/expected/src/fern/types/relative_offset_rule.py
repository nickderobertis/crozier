

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .relative_offset_rule_direction import RelativeOffsetRuleDirection


class RelativeOffsetRule(UniversalBaseModel):
    direction: RelativeOffsetRuleDirection
    source_rule: typing_extensions.Annotated[str, FieldMetadata(alias="sourceRule"), pydantic.Field(alias="sourceRule")]
    target_rule: typing_extensions.Annotated[str, FieldMetadata(alias="targetRule"), pydantic.Field(alias="targetRule")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

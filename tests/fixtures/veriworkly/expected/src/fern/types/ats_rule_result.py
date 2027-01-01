

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ats_rule_result_severity import AtsRuleResultSeverity


class AtsRuleResult(UniversalBaseModel):
    id: typing.Optional[str] = None
    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    One of: parse, contact, structure, content, format.
    """

    severity: typing.Optional[AtsRuleResultSeverity] = None
    passed: typing.Optional[bool] = None
    evidence: typing.Optional[str] = None
    score_impact: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="scoreImpact"), pydantic.Field(alias="scoreImpact")
    ] = None
    fix: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

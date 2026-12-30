

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1rule_set import GoogleCloudContentwarehouseV1RuleSet


class GoogleCloudContentwarehouseV1UpdateRuleSetRequest(UniversalBaseModel):
    """
    Request message for RuleSetService.UpdateRuleSet.
    """

    rule_set: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RuleSet],
        FieldMetadata(alias="ruleSet"),
        pydantic.Field(alias="ruleSet", description="Required. The rule set to update."),
    ] = None
    """
    Required. The rule set to update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

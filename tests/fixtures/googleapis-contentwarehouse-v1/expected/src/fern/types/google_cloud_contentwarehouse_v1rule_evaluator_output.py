

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1invalid_rule import GoogleCloudContentwarehouseV1InvalidRule
from .google_cloud_contentwarehouse_v1rule import GoogleCloudContentwarehouseV1Rule


class GoogleCloudContentwarehouseV1RuleEvaluatorOutput(UniversalBaseModel):
    """
    Represents the output of the Rule Evaluator.
    """

    invalid_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1InvalidRule]],
        FieldMetadata(alias="invalidRules"),
        pydantic.Field(
            alias="invalidRules",
            description="A subset of triggered rules that failed the validation check(s) after parsing.",
        ),
    ] = None
    """
    A subset of triggered rules that failed the validation check(s) after parsing.
    """

    matched_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1Rule]],
        FieldMetadata(alias="matchedRules"),
        pydantic.Field(
            alias="matchedRules", description="A subset of triggered rules that are evaluated true for a given request."
        ),
    ] = None
    """
    A subset of triggered rules that are evaluated true for a given request.
    """

    triggered_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1Rule]],
        FieldMetadata(alias="triggeredRules"),
        pydantic.Field(
            alias="triggeredRules",
            description="List of rules fetched from database for the given request trigger type.",
        ),
    ] = None
    """
    List of rules fetched from database for the given request trigger type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

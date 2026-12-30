

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1rule_actions_pair import GoogleCloudContentwarehouseV1RuleActionsPair


class GoogleCloudContentwarehouseV1ActionExecutorOutput(UniversalBaseModel):
    """
    Represents the output of the Action Executor.
    """

    rule_actions_pairs: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1RuleActionsPair]],
        FieldMetadata(alias="ruleActionsPairs"),
        pydantic.Field(alias="ruleActionsPairs", description="List of rule and corresponding actions result."),
    ] = None
    """
    List of rule and corresponding actions result.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1action_output import GoogleCloudContentwarehouseV1ActionOutput
from .google_cloud_contentwarehouse_v1rule import GoogleCloudContentwarehouseV1Rule


class GoogleCloudContentwarehouseV1RuleActionsPair(UniversalBaseModel):
    """
    Represents a rule and outputs of associated actions.
    """

    action_outputs: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1ActionOutput]],
        FieldMetadata(alias="actionOutputs"),
        pydantic.Field(
            alias="actionOutputs", description="Outputs of executing the actions associated with the above rule."
        ),
    ] = None
    """
    Outputs of executing the actions associated with the above rule.
    """

    rule: typing.Optional[GoogleCloudContentwarehouseV1Rule] = pydantic.Field(default=None)
    """
    Represents the rule.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

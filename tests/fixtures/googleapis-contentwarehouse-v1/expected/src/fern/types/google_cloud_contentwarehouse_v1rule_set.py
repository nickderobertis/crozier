

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1rule import GoogleCloudContentwarehouseV1Rule


class GoogleCloudContentwarehouseV1RuleSet(UniversalBaseModel):
    """
    Represents a set of rules from a single customer.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short description of the rule-set.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The resource name of the rule set. Managed internally. Format: projects/{project_number}/locations/{location}/ruleSet/{rule_set_id}. The name is ignored when creating a rule set.
    """

    rules: typing.Optional[typing.List[GoogleCloudContentwarehouseV1Rule]] = pydantic.Field(default=None)
    """
    List of rules given by the customer.
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source of the rules i.e., customer name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

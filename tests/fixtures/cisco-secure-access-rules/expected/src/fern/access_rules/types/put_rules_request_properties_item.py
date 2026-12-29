

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PutRulesRequestPropertiesItem(UniversalBaseModel):
    """
    Set the `ruleIsEnabled` property on the rule.
    """

    rule_is_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ruleIsEnabled"),
        pydantic.Field(alias="ruleIsEnabled", description="Specifies whether the rule is enabled."),
    ] = None
    """
    Specifies whether the rule is enabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

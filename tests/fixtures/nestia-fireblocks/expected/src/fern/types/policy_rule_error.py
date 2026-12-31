

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_rule_error_error_field import PolicyRuleErrorErrorField


class PolicyRuleError(UniversalBaseModel):
    """
    Rule validation result error
    """

    error_message: typing_extensions.Annotated[
        str, FieldMetadata(alias="errorMessage"), pydantic.Field(alias="errorMessage", description="Error message")
    ]
    """
    Error message
    """

    error_code: typing_extensions.Annotated[
        float, FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode", description="error code")
    ]
    """
    error code
    """

    error_code_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="errorCodeName"), pydantic.Field(alias="errorCodeName", description="error code name")
    ]
    """
    error code name
    """

    error_field: typing_extensions.Annotated[
        PolicyRuleErrorErrorField,
        FieldMetadata(alias="errorField"),
        pydantic.Field(
            alias="errorField",
            description="The field which the error relates to\n* operator - transaction initiator\n* operators - transaction initiators\n* authorizationGroups - transaction authorizer groups\n* designatedSigner - transaction signer\n* designatedSigners - transaction signers\n* contractMethods - contract methods\n* amountAggregation - transaction amount aggregation configuration\n* src - transaction source asset configuration\n* dst - transaction destination asset configuration",
        ),
    ]
    """
    The field which the error relates to
    * operator - transaction initiator
    * operators - transaction initiators
    * authorizationGroups - transaction authorizer groups
    * designatedSigner - transaction signer
    * designatedSigners - transaction signers
    * contractMethods - contract methods
    * amountAggregation - transaction amount aggregation configuration
    * src - transaction source asset configuration
    * dst - transaction destination asset configuration
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

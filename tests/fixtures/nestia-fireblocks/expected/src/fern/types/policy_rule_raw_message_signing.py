

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .policy_rule_raw_message_signing_derivation_path import PolicyRuleRawMessageSigningDerivationPath


class PolicyRuleRawMessageSigning(UniversalBaseModel):
    """
    Raw message signing configuration
    """

    algorithm: typing.Optional[str] = None
    derivation_path: typing_extensions.Annotated[
        typing.Optional[PolicyRuleRawMessageSigningDerivationPath],
        FieldMetadata(alias="derivationPath"),
        pydantic.Field(alias="derivationPath"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

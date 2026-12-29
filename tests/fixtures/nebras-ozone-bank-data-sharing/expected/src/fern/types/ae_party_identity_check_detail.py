

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .iso_date_time import IsoDateTime


class AePartyIdentityCheckDetail(UniversalBaseModel):
    """
    Identifes the method used by PASP for checking the evidence for verification.
    Representing the checks done in relation to the evidence
    """

    check_method: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="checkMethod"),
        pydantic.Field(
            alias="checkMethod",
            description="Identifes the method used by PASP for checking the evidence for verification\nString representing the check done, this includes processes such as checking the authenticity of the document, or verifying the user's biometric against an identity document.",
        ),
    ] = None
    """
    Identifes the method used by PASP for checking the evidence for verification
    String representing the check done, this includes processes such as checking the authenticity of the document, or verifying the user's biometric against an identity document.
    """

    organization: typing.Optional[str] = pydantic.Field(default=None)
    """
    String denoting the legal entity that performed the check. This SHOULD be included if the OP did not perform the check itself
    """

    txn: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier referring to the identity verification transaction. The OP MUST ensure that this is present when EvidenceRef element is used. The OP MUST ensure that the transaction identifier can be resolved into transaction details during an audit
    """

    time: typing.Optional[IsoDateTime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

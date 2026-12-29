

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CbuaeVerifiedClaimVerificationAssuranceProcessAssuranceDetailsItemEvidenceRefItemEvidenceMetadata(
    UniversalBaseModel
):
    """
    Object indicating any meta data about the evidence that is required by the AssuranceProcess in order to demonstrate compliance with the TrustFramework. It has the following sub-elements
    """

    evidence_classification: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="evidenceClassification"),
        pydantic.Field(
            alias="evidenceClassification",
            description="The classification of the evidence metadata used in verifying a given customer",
        ),
    ]
    """
    The classification of the evidence metadata used in verifying a given customer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

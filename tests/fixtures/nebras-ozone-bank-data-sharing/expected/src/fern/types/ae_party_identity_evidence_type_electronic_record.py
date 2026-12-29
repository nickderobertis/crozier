

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_check_detail import AePartyIdentityCheckDetail
from .ae_party_identity_evidence_type_electronic_record_attachments import (
    AePartyIdentityEvidenceTypeElectronicRecordAttachments,
)
from .electronic_record_properties import ElectronicRecordProperties
from .iso_date_time import IsoDateTime


class AePartyIdentityEvidenceTypeElectronicRecord(UniversalBaseModel):
    """
    Electronic Record Evidence
    """

    check_details: typing_extensions.Annotated[
        typing.Optional[typing.List[AePartyIdentityCheckDetail]],
        FieldMetadata(alias="checkDetails"),
        pydantic.Field(
            alias="checkDetails",
            description="Details of one-or-more methods used to verify an electronic record that asserts the identity of the customer",
        ),
    ] = None
    """
    Details of one-or-more methods used to verify an electronic record that asserts the identity of the customer
    """

    time: typing.Optional[IsoDateTime] = None
    record: typing.Optional[ElectronicRecordProperties] = None
    attachments: typing.Optional[AePartyIdentityEvidenceTypeElectronicRecordAttachments] = pydantic.Field(default=None)
    """
    Attachments that provide evidence of the electronic records used to verify the identity of the customer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

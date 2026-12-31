

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cert_info import CertInfo
from .csr_info import CsrInfo
from .inbound_enrollment_state import InboundEnrollmentState


class InboundEnrollment(UniversalBaseModel):
    certificate: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded
    """

    csr: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded
    """

    state: typing.Optional[InboundEnrollmentState] = None
    cert_info: typing_extensions.Annotated[
        typing.Optional[CertInfo], FieldMetadata(alias="certInfo"), pydantic.Field(alias="certInfo")
    ] = None
    csr_info: typing_extensions.Annotated[
        typing.Optional[CsrInfo], FieldMetadata(alias="csrInfo"), pydantic.Field(alias="csrInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

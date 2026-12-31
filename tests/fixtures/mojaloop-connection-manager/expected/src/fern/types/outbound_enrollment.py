

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cert_info import CertInfo
from .csr_info import CsrInfo
from .valid_invalid_state import ValidInvalidState
from .validation_list import ValidationList
from .validation_state import ValidationState


class OutboundEnrollment(UniversalBaseModel):
    id: typing.Optional[int] = None
    certificate: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded
    """

    csr: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded
    """

    cert_info: typing_extensions.Annotated[
        typing.Optional[CertInfo], FieldMetadata(alias="certInfo"), pydantic.Field(alias="certInfo")
    ] = None
    csr_info: typing_extensions.Annotated[
        typing.Optional[CsrInfo], FieldMetadata(alias="csrInfo"), pydantic.Field(alias="csrInfo")
    ] = None
    state: typing.Optional[ValidInvalidState] = None
    validations: typing.Optional[ValidationList] = None
    validation_state: typing_extensions.Annotated[
        typing.Optional[ValidationState],
        FieldMetadata(alias="validationState"),
        pydantic.Field(alias="validationState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

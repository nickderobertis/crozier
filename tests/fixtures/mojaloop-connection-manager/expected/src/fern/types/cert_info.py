

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cert_info_issuer import CertInfoIssuer
from .cert_info_subject import CertInfoSubject


class CertInfo(UniversalBaseModel):
    """
    Certificate contents and info
    """

    subject: typing.Optional[CertInfoSubject] = None
    issuer: typing.Optional[CertInfoIssuer] = None
    subject_alternative_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="subjectAlternativeNames"),
        pydantic.Field(alias="subjectAlternativeNames"),
    ] = None
    serial_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serialNumber"), pydantic.Field(alias="serialNumber")
    ] = None
    not_before: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="notBefore"),
        pydantic.Field(alias="notBefore", description="ISO date format"),
    ] = None
    """
    ISO date format
    """

    not_after: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="notAfter"),
        pydantic.Field(alias="notAfter", description="ISO date format"),
    ] = None
    """
    ISO date format
    """

    signature_algorithm: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="signatureAlgorithm"), pydantic.Field(alias="signatureAlgorithm")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

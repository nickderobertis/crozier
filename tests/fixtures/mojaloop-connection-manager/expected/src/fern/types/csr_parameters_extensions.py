

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .csr_parameters_extensions_subject_alt_name import CsrParametersExtensionsSubjectAltName


class CsrParametersExtensions(UniversalBaseModel):
    """
    X.509 extensions.
    """

    subject_alt_name: typing_extensions.Annotated[
        typing.Optional[CsrParametersExtensionsSubjectAltName],
        FieldMetadata(alias="subjectAltName"),
        pydantic.Field(
            alias="subjectAltName",
            description="Subject alternative names extension. See https://www.openssl.org/docs/manmaster/man5/x509v3_config.html#Subject-Alternative-Name",
        ),
    ] = None
    """
    Subject alternative names extension. See https://www.openssl.org/docs/manmaster/man5/x509v3_config.html#Subject-Alternative-Name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

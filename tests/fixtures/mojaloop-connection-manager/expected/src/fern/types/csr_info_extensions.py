

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .csr_info_extensions_subject_alt_name import CsrInfoExtensionsSubjectAltName


class CsrInfoExtensions(UniversalBaseModel):
    subject_alt_name: typing_extensions.Annotated[
        typing.Optional[CsrInfoExtensionsSubjectAltName],
        FieldMetadata(alias="subjectAltName"),
        pydantic.Field(alias="subjectAltName"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

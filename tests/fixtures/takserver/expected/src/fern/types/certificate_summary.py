

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CertificateSummary(UniversalBaseModel):
    issuer_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="issuerDN"), pydantic.Field(alias="issuerDN")
    ] = None
    subject_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subjectDN"), pydantic.Field(alias="subjectDN")
    ] = None
    serial_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="serialNumber"), pydantic.Field(alias="serialNumber")
    ] = None
    finger_print: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fingerPrint"), pydantic.Field(alias="fingerPrint")
    ] = None
    max_hops: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxHops"), pydantic.Field(alias="maxHops")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

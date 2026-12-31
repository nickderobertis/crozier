

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CsrInfoExtensionsSubjectAltName(UniversalBaseModel):
    dns: typing.Optional[typing.List[str]] = None
    ips: typing.Optional[typing.List[str]] = None
    email_addresses: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="emailAddresses"), pydantic.Field(alias="emailAddresses")
    ] = None
    uris: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

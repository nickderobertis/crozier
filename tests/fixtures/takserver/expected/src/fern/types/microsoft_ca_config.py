

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MicrosoftCaConfig(UniversalBaseModel):
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    truststore: typing.Optional[str] = None
    truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststorePass"), pydantic.Field(alias="truststorePass")
    ] = None
    svc_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="svcUrl"), pydantic.Field(alias="svcUrl")
    ] = None
    template_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="templateName"), pydantic.Field(alias="templateName")
    ] = None
    trust_all_hosts: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="trustAllHosts"), pydantic.Field(alias="trustAllHosts")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

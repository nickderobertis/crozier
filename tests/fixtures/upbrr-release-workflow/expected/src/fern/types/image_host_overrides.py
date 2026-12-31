

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageHostOverrides(UniversalBaseModel):
    failed_hosts: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="FailedHosts"), pydantic.Field(alias="FailedHosts")
    ]
    preferred_host: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PreferredHost"), pydantic.Field(alias="PreferredHost")
    ] = None
    skip_upload: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="SkipUpload"), pydantic.Field(alias="SkipUpload")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

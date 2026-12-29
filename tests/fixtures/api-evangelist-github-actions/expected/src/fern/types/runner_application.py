

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RunnerApplication(UniversalBaseModel):
    os: typing.Optional[str] = None
    architecture: typing.Optional[str] = None
    download_url: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    temp_download_token: typing.Optional[str] = None
    sha256checksum: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sha256_checksum"), pydantic.Field(alias="sha256_checksum")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

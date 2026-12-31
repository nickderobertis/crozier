

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadImageHosting(UniversalBaseModel):
    preferred_host: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="preferredHost"), pydantic.Field(alias="preferredHost")
    ] = None
    skip_upload: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="skipUpload"), pydantic.Field(alias="skipUpload")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

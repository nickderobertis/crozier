

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class UploadAlterImageResponse(UniversalBaseModel):
    uploaded_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="uploadedIds"), pydantic.Field(alias="uploadedIds")
    ] = None
    primary_upload_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="primaryUploadId"), pydantic.Field(alias="primaryUploadId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

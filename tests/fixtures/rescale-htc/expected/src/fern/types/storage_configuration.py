

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageConfiguration(UniversalBaseModel):
    bucket_name: typing_extensions.Annotated[str, FieldMetadata(alias="bucketName"), pydantic.Field(alias="bucketName")]
    kms_key_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="kmsKeyId"), pydantic.Field(alias="kmsKeyId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

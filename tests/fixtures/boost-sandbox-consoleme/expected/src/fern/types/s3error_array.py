

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .s3error import S3Error


class S3ErrorArray(UniversalBaseModel):
    s3errors: typing_extensions.Annotated[
        typing.Optional[typing.List[S3Error]], FieldMetadata(alias="s3_errors"), pydantic.Field(alias="s3_errors")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

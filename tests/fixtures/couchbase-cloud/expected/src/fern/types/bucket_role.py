

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bucket_role_types import BucketRoleTypes


class BucketRole(UniversalBaseModel):
    """
    Specifies the roles of the user for the given bucket
    """

    bucket_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="bucketName"), pydantic.Field(alias="bucketName", description="Bucket Name")
    ]
    """
    Bucket Name
    """

    bucket_access: typing_extensions.Annotated[
        typing.List[BucketRoleTypes], FieldMetadata(alias="bucketAccess"), pydantic.Field(alias="bucketAccess")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

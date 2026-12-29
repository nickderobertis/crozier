

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .list_attribute_list_type import ListAttributeListType


class ListAttribute(UniversalBaseModel):
    account_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Optimizely account
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the List Attribute has been archived
    """

    aws_access_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    AWS access key to upload List Attribute source file to S3
    """

    aws_secret_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    AWS secret key to upload List Attribute source file to S3
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time when the List Attribute was created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of the List Attribute
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the List Attribute
    """

    key_field: str = pydantic.Field()
    """
    The name of the object which holds targeting ids on your website
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the List Attribute was modified
    """

    list_content: typing.Optional[str] = pydantic.Field(default=None)
    """
    A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.
    """

    list_type: typing.Optional[ListAttributeListType] = pydantic.Field(default=None)
    """
    The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)
    """

    name: str = pydantic.Field()
    """
    A unique, human-readable name for the List Attribute
    """

    project_id: int = pydantic.Field()
    """
    The ID of the project the List Attribute belongs to
    """

    s3path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3_path"),
        pydantic.Field(
            alias="s3_path",
            description="S3 path containing files used to populate the List Attribute with data. Can be used with an S3 client or CLI to upload data.",
        ),
    ] = None
    """
    S3 path containing files used to populate the List Attribute with data. Can be used with an S3 client or CLI to upload data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

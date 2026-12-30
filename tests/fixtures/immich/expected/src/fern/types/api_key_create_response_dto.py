

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_key_response_dto import ApiKeyResponseDto
from .permission import Permission


class ApiKeyCreateResponseDto(UniversalBaseModel):
    api_key: typing_extensions.Annotated[
        ApiKeyResponseDto, FieldMetadata(alias="apiKey"), pydantic.Field(alias="apiKey")
    ]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    id: str = pydantic.Field()
    """
    API key ID
    """

    name: str = pydantic.Field()
    """
    API key name
    """

    permissions: typing.List[Permission] = pydantic.Field()
    """
    List of permissions
    """

    secret: str = pydantic.Field()
    """
    API key secret (only shown once)
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

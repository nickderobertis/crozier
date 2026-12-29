

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .meta_api_version import MetaApiVersion


class Meta(UniversalBaseModel):
    api_version: typing_extensions.Annotated[
        typing.Optional[MetaApiVersion], FieldMetadata(alias="apiVersion"), pydantic.Field(alias="apiVersion")
    ] = None
    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    HTTP status code
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .secret_content import SecretContent


class ResourceSecretContentData(UniversalBaseModel):
    """
    Content data for resource object attribute containing secret content
    """

    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="Resource identifier")
    ]
    """
    Resource identifier
    """

    name: str = pydantic.Field()
    """
    Resource name
    """

    content: typing.Optional[SecretContent] = pydantic.Field(default=None)
    """
    Secret content of the resource object
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

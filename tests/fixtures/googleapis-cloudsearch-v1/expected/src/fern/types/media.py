

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Media(UniversalBaseModel):
    """
    Media resource.
    """

    resource_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resourceName"),
        pydantic.Field(alias="resourceName", description="Name of the media resource."),
    ] = None
    """
    Name of the media resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

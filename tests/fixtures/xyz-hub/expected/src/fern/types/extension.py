

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Extension(UniversalBaseModel):
    """
    The extension definition which allows the space's content to be based on an existing space. The entities in the extension space override the features with the same id in the extended space.
    """

    space_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="spaceId"),
        pydantic.Field(alias="spaceId", description="The space id in which this space is extending"),
    ]
    """
    The space id in which this space is extending
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

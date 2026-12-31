

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class DataArrayReadApiGetObjectArraysResponseItemUid(UniversalBaseModel):
    """
    Array identifiers
    """

    path_in_resource: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pathInResource"),
        pydantic.Field(alias="pathInResource", description="Identifier of the array inside the container."),
    ] = None
    """
    Identifier of the array inside the container.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Uri of the array container.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

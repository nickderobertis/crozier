

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PeopleResponse(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether people are enabled
    """

    minimum_faces: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minimumFaces"),
        pydantic.Field(alias="minimumFaces", description="People face threshold"),
    ] = None
    """
    People face threshold
    """

    sidebar_web: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="sidebarWeb"),
        pydantic.Field(alias="sidebarWeb", description="Whether people appear in web sidebar"),
    ]
    """
    Whether people appear in web sidebar
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

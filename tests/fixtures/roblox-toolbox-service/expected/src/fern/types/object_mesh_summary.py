

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ObjectMeshSummary(UniversalBaseModel):
    """
    Provides a summary of the mesh characteristics of an object, such as triangle and vertex counts.
    """

    triangles: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of triangles in the object's mesh.
    """

    vertices: typing.Optional[int] = pydantic.Field(default=None)
    """
    The total number of vertices in the object's mesh.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RouteManifestSummaryMethodCounts(UniversalBaseModel):
    get: typing_extensions.Annotated[typing.Optional[int], FieldMetadata(alias="GET"), pydantic.Field(alias="GET")] = (
        None
    )
    head: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="HEAD"), pydantic.Field(alias="HEAD")
    ] = None
    post: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="POST"), pydantic.Field(alias="POST")
    ] = None
    put: typing_extensions.Annotated[typing.Optional[int], FieldMetadata(alias="PUT"), pydantic.Field(alias="PUT")] = (
        None
    )
    patch: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="PATCH"), pydantic.Field(alias="PATCH")
    ] = None
    delete: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DELETE"), pydantic.Field(alias="DELETE")
    ] = None
    options: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="OPTIONS"), pydantic.Field(alias="OPTIONS")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

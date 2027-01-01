

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .feature_collection import FeatureCollection


class Changeset(UniversalBaseModel):
    """
    A Changeset includes three FeatureCollection objects grouped by the operations inserted, updated, deleted.
    """

    type: typing.Optional[str] = None
    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    The author who performed the changes.
    """

    inserted: typing.Optional[typing.List[FeatureCollection]] = pydantic.Field(default=None)
    """
    FeatureCollection of inserted features.
    """

    updated: typing.Optional[typing.List[FeatureCollection]] = pydantic.Field(default=None)
    """
    FeatureCollection of updated features.
    """

    deleted: typing.Optional[typing.List[FeatureCollection]] = pydantic.Field(default=None)
    """
    FeatureCollection of deleted features.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt",
            description="The UNIX Epoch time of when this object has been created (in milliseconds since 01.01.1970).",
        ),
    ] = None
    """
    The UNIX Epoch time of when this object has been created (in milliseconds since 01.01.1970).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .feature_collection import FeatureCollection


class FeatureCollectionIterable(FeatureCollection):
    handle: typing.Optional[str] = pydantic.Field(default=None)
    """
    The handle of the next batch.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(alias="nextPageToken", description="The nextPageToken of the next batch."),
    ] = None
    """
    The nextPageToken of the next batch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

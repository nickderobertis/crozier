

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .data_array_read_api_get_object_arrays_response_item_array_type import (
    DataArrayReadApiGetObjectArraysResponseItemArrayType,
)
from .data_array_read_api_get_object_arrays_response_item_uid import DataArrayReadApiGetObjectArraysResponseItemUid


class DataArrayReadApiGetObjectArraysResponseItem(UniversalBaseModel):
    array_type: typing_extensions.Annotated[
        typing.Optional[DataArrayReadApiGetObjectArraysResponseItemArrayType],
        FieldMetadata(alias="arrayType"),
        pydantic.Field(alias="arrayType"),
    ] = None
    custom_data: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="customData"), pydantic.Field(alias="customData")
    ]
    dimensions: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Number of items in each dimension
    """

    preferred_subarray_dimensions: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="preferredSubarrayDimensions"),
        pydantic.Field(
            alias="preferredSubarrayDimensions", description="Recommended slice dimensions when accessing data"
        ),
    ] = None
    """
    Recommended slice dimensions when accessing data
    """

    store_last_write: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="storeLastWrite"),
        pydantic.Field(alias="storeLastWrite", description="Date of first write in store"),
    ] = None
    """
    Date of first write in store
    """

    uid: DataArrayReadApiGetObjectArraysResponseItemUid = pydantic.Field()
    """
    Array identifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

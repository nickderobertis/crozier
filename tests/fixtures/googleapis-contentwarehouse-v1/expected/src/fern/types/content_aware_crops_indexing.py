

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ContentAwareCropsIndexing(UniversalBaseModel):
    mustang_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mustangBytes"),
        pydantic.Field(
            alias="mustangBytes",
            description="Compact representation for Mustang storage. See image/search/utils/packed_crops.h for details on the packing format.",
        ),
    ] = None
    """
    Compact representation for Mustang storage. See image/search/utils/packed_crops.h for details on the packing format.
    """

    mustang_bytes_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="mustangBytesVersion"), pydantic.Field(alias="mustangBytesVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

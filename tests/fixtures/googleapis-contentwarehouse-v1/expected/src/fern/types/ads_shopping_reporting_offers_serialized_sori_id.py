

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdsShoppingReportingOffersSerializedSoriId(UniversalBaseModel):
    """
    The serialized form of a SORI id. NOTE that this proto is stored in V4/O4 index and that new fields should not be added without getting an agreement from the serving team as well.
    """

    high_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="highId"), pydantic.Field(alias="highId")
    ] = None
    low_id1: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lowId1"), pydantic.Field(alias="lowId1")
    ] = None
    low_id2: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lowId2"), pydantic.Field(alias="lowId2")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

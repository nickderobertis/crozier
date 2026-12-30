

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ads_shopping_reporting_offers_serialized_sori_id import AdsShoppingReportingOffersSerializedSoriId


class ShoppingWebentityShoppingAnnotationSoriVersionId(UniversalBaseModel):
    """
    Versioning Information used for Logging Purposes. See go/sori-logjoining.
    """

    f1commit_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="f1CommitTimestampMicros"),
        pydantic.Field(alias="f1CommitTimestampMicros"),
    ] = None
    opaque_sori_id: typing_extensions.Annotated[
        typing.Optional[AdsShoppingReportingOffersSerializedSoriId],
        FieldMetadata(alias="opaqueSoriId"),
        pydantic.Field(alias="opaqueSoriId"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityShoppingShoppingAttachmentLocale(UniversalBaseModel):
    language_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="languageId"),
        pydantic.Field(
            alias="languageId",
            description="Use integers for fast scoring. Note: 26 is UNKNOWN_LANGUAGE_ID, 0 is UNKNOWN region, see i18n::languages::Language and StableInternalRegionconverter Use -1 as default for both.",
        ),
    ] = None
    """
    Use integers for fast scoring. Note: 26 is UNKNOWN_LANGUAGE_ID, 0 is UNKNOWN region, see i18n::languages::Language and StableInternalRegionconverter Use -1 as default for both.
    """

    region_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="regionId"), pydantic.Field(alias="regionId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ocean_locale_viewability import OceanLocaleViewability


class OceanVolumeViewabilityLocale(UniversalBaseModel):
    deprecated_view_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="DEPRECATEDViewType"), pydantic.Field(alias="DEPRECATEDViewType")
    ] = None
    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The two-character ISO country code for the locale.
    """

    viewability: typing.Optional[OceanLocaleViewability] = pydantic.Field(default=None)
    """
    The viewability specified for this locale.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

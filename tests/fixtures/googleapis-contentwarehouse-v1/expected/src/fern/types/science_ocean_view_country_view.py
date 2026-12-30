

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScienceOceanViewCountryView(UniversalBaseModel):
    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CountryCode"),
        pydantic.Field(alias="CountryCode", description="No CountryCode means default viewability. two letter code"),
    ] = None
    """
    No CountryCode means default viewability. two letter code
    """

    view_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ViewType"),
        pydantic.Field(alias="ViewType", description="enum in ocean::LocaleViewability::ViewType"),
    ] = None
    """
    enum in ocean::LocaleViewability::ViewType
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

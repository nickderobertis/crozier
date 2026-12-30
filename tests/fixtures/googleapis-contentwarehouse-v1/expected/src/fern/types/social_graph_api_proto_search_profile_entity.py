

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoSearchProfileEntity(UniversalBaseModel):
    """
    This proto represents either a KG-entity, as represented by it's MID, or free-string text.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description="Corresponding country code. Refer to go/people-search-dashboard for code list.",
        ),
    ] = None
    """
    Corresponding country code. Refer to go/people-search-dashboard for code list.
    """

    entity: typing.Optional[str] = pydantic.Field(default=None)
    """
    Corresponding mid in KG.
    """

    name: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Custom name of entity if there is no corresponding place/entity in KG (mid)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

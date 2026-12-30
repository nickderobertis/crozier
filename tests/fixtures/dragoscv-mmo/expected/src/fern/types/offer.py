

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .launch_data import LaunchData
from .offer_type import OfferType


class Offer(UniversalBaseModel):
    provider_id: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="providerId"),
        pydantic.Field(alias="providerId", description="TMDB watch-provider id."),
    ]
    """
    TMDB watch-provider id.
    """

    name: str
    logo: typing.Optional[str] = pydantic.Field(default=None)
    """
    TMDB logo path.
    """

    type: OfferType
    link: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exact deep link (Movie of the Night); absent with TMDB/JustWatch data.
    """

    launch: LaunchData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .availability_source import AvailabilitySource
from .offer import Offer


class Availability(UniversalBaseModel):
    offers: typing.List[Offer]
    source: AvailabilitySource
    attribution: typing.List[str] = pydantic.Field()
    """
    Data-source credits that must be shown (JustWatch, Movie of the Night).
    """

    fetched_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fetchedAt"), pydantic.Field(alias="fetchedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

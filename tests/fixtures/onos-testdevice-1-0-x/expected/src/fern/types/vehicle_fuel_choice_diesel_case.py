

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VehicleFuelChoiceDieselCase(UniversalBaseModel):
    """
    Diesel case
    """

    max_bio_diesel_percent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="max-bio-diesel-percent"),
        pydantic.Field(
            alias="max-bio-diesel-percent", description="The maximum percent of bio-diesel the engine can accept"
        ),
    ] = None
    """
    The maximum percent of bio-diesel the engine can accept
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

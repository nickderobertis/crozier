

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .en_ocean_status_health import EnOceanStatusHealth


class EnOceanStatus(UniversalBaseModel):
    """
    Status of the EnOcean service
    """

    free_eur_ids: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="freeEurIds"),
        pydantic.Field(
            alias="freeEurIds",
            description="The number of EnOcean radio ids that can additionally be paired.\nA device may consist of multiple EnOcean radio ids.",
        ),
    ] = None
    """
    The number of EnOcean radio ids that can additionally be paired.
    A device may consist of multiple EnOcean radio ids.
    """

    health: typing.Optional[EnOceanStatusHealth] = pydantic.Field(default=None)
    """
    Health status of the EnOcean chip communication
    """

    max_eur_ids: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxEurIds"),
        pydantic.Field(
            alias="maxEurIds",
            description="The maximum number of EnOcean radio ids can be paired.\nA device may consist of multiple EnOcean radio ids.",
        ),
    ] = None
    """
    The maximum number of EnOcean radio ids can be paired.
    A device may consist of multiple EnOcean radio ids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

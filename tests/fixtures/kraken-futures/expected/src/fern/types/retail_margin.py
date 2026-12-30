

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RetailMargin(UniversalBaseModel):
    contracts: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of contracts.
    """

    initial_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="initialMargin"),
        pydantic.Field(alias="initialMargin", description="The initial margin requirement."),
    ] = None
    """
    The initial margin requirement.
    """

    maintenance_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maintenanceMargin"),
        pydantic.Field(alias="maintenanceMargin", description="The maintenance margin requirement."),
    ] = None
    """
    The maintenance margin requirement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

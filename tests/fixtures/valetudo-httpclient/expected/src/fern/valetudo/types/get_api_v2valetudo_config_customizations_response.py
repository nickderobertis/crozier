

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2ValetudoConfigCustomizationsResponse(UniversalBaseModel):
    friendly_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="friendlyName"),
        pydantic.Field(
            alias="friendlyName", description="An optional user-defined friendly name for the Valetudo instance"
        ),
    ] = None
    """
    An optional user-defined friendly name for the Valetudo instance
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

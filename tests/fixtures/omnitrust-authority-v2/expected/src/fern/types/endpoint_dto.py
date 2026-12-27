

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EndpointDto(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="Object identifier")
    ]
    """
    Object identifier
    """

    name: str = pydantic.Field()
    """
    Object Name
    """

    context: str = pydantic.Field()
    """
    Context of the Endpoint
    """

    method: str = pydantic.Field()
    """
    Method to be used for the Endpoint
    """

    required: bool = pydantic.Field()
    """
    True if the Endpoint is required for implementation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

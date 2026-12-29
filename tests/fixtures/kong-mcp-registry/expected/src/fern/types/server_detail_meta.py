

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerDetailMeta(UniversalBaseModel):
    """
    Extension metadata using reverse DNS namespacing for vendor-specific data
    """

    io_modelcontextprotocol_registry_publisher_provided: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="io.modelcontextprotocol.registry/publisher-provided"),
        pydantic.Field(
            alias="io.modelcontextprotocol.registry/publisher-provided",
            description="Publisher-provided metadata for downstream registries",
        ),
    ] = None
    """
    Publisher-provided metadata for downstream registries
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

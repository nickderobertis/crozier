

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchAspect(UniversalBaseModel):
    """
    Product aspect.
    """

    fallback_aspect: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fallbackAspect"),
        pydantic.Field(
            alias="fallbackAspect", description="Product aspect to be used if non of the other aspects exist."
        ),
    ] = None
    """
    Product aspect to be used if non of the other aspects exist.
    """

    saft_aspect: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="saftAspect"),
        pydantic.Field(alias="saftAspect", description="Product aspect produced by running SAFT annotation."),
    ] = None
    """
    Product aspect produced by running SAFT annotation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

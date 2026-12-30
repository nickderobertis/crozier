

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BiasingPerDocDataBiasingField(UniversalBaseModel):
    """
    Metadata fields on which we can bias (sort) search results independently from the normal ranking using a ScoreAdjuster
    """

    name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Name"),
        pydantic.Field(
            alias="Name", description="Fingerprint of the attribute name (no need to keep long field names)"
        ),
    ] = None
    """
    Fingerprint of the attribute name (no need to keep long field names)
    """

    value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Value"),
        pydantic.Field(alias="Value", description="Biasing value translated into a double for uniform comparison"),
    ] = None
    """
    Biasing value translated into a double for uniform comparison
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

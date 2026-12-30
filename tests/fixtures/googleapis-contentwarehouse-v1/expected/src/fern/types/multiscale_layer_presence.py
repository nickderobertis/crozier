

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MultiscaleLayerPresence(UniversalBaseModel):
    """
    Defines the presence of a layer (previously called "scale").
    """

    implicit_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="implicitLength"),
        pydantic.Field(
            alias="implicitLength",
            description="If the layer is not materialized but things point into it, this gives the effective length.",
        ),
    ] = None
    """
    If the layer is not materialized but things point into it, this gives the effective length.
    """

    present: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the layer is present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

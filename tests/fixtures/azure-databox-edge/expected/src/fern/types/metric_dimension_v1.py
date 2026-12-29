

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MetricDimensionV1(UniversalBaseModel):
    """
    Metric Dimension v1.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name of the metrics dimension."),
    ] = None
    """
    Display name of the metrics dimension.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the metrics dimension.
    """

    to_be_exported_for_shoebox: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="toBeExportedForShoebox"),
        pydantic.Field(alias="toBeExportedForShoebox", description="To be exported to shoe box."),
    ] = None
    """
    To be exported to shoe box.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

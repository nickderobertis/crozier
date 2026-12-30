

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreCellCoveringProto(UniversalBaseModel):
    """
    This protocol buffer holds S2 cell covering for the feature. See util/geometry/s2cell_union.h for more information on S2 cells. See geostore/base/public/cellcovering.h for utility functions.
    """

    cell_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="cellId"),
        pydantic.Field(
            alias="cellId",
            description="Array of S2 cell ids that represent the covering. There is no preset limit on how many cells can be used.",
        ),
    ] = None
    """
    Array of S2 cell ids that represent the covering. There is no preset limit on how many cells can be used.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

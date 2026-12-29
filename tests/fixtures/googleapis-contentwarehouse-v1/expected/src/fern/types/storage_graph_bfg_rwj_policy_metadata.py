

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageGraphBfgRwjPolicyMetadata(UniversalBaseModel):
    """
    Metadata fields for Real World Journey. See go/rwj-kg-dg for details.
    """

    eligible_surfaces: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="eligibleSurfaces"),
        pydantic.Field(
            alias="eligibleSurfaces",
            description="Int values correspond to the usecases used in CDS. See: google3/googlebase/verticals/model/usecase_id.proto.",
        ),
    ] = None
    """
    Int values correspond to the usecases used in CDS. See: google3/googlebase/verticals/model/usecase_id.proto.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

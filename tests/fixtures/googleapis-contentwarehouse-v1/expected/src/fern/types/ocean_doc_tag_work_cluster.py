

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanDocTagWorkCluster(UniversalBaseModel):
    """
    Details of the work cluster for this Volume.
    """

    cluster_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="clusterSize"), pydantic.Field(alias="clusterSize")
    ] = None
    work_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workId"), pydantic.Field(alias="workId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htc_cluster import HtcCluster


class HtcClusterStatusResponse(UniversalBaseModel):
    gcp_project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gcpProjectId"), pydantic.Field(alias="gcpProjectId")
    ] = None
    clusters: typing.Optional[typing.List[HtcCluster]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

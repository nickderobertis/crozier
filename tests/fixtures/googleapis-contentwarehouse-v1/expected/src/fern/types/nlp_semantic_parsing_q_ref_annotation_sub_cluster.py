

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingQRefAnnotationSubCluster(UniversalBaseModel):
    """
    Keeps track of any individual clusters this mid is a member of. Cluster_id and cluster_sibling_mid stores the cluster all together, while the subcluster keeps track of each individual cluster information separately.
    """

    cluster_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clusterId"), pydantic.Field(alias="clusterId")
    ] = None
    cluster_set_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clusterSetScore"), pydantic.Field(alias="clusterSetScore")
    ] = None
    cluster_sibling_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="clusterSiblingMid"),
        pydantic.Field(alias="clusterSiblingMid"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

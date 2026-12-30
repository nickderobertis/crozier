

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClusterGroupRequestResponseDto(UniversalBaseModel):
    cluster_group_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="clusterGroupId"),
        pydantic.Field(alias="clusterGroupId", description="Cluster group the user is invited to join"),
    ]
    """
    Cluster group the user is invited to join
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    id: str = pydantic.Field()
    """
    Request ID
    """

    user_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="userId"),
        pydantic.Field(alias="userId", description="User the request was created for"),
    ]
    """
    User the request was created for
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

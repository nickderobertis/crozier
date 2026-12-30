

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryWebrefClusterProtoMidListRule(UniversalBaseModel):
    """
    A rule that defines a Cluster based on a list of mids. It creates a single Set, and makes it the parent of each of the mids in the list.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Id of this rule; this is used to generate ids for the synthetic entities created for a cluster. Required.
    """

    mid: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The mids of the entities that will be made into a cluster.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

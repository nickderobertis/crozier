

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lineage_entry_fidelity import LineageEntryFidelity
from .resource_node_type import ResourceNodeType


class LineageEntry(UniversalBaseModel):
    lineage_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Immutable resource identity across orgs
    """

    target_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource ID in the destination org
    """

    resource_type: typing.Optional[ResourceNodeType] = None
    blueprint_instance_ids: typing.Optional[typing.List[str]] = None
    fidelity: typing.Optional[LineageEntryFidelity] = None
    last_synced_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

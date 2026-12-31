

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .selected_resources_exported_root_resources_item import SelectedResourcesExportedRootResourcesItem


class SelectedResources(UniversalBaseModel):
    exported_root_resources: typing.List[SelectedResourcesExportedRootResourcesItem]
    selected_resources: typing.List[str]
    pipeline_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Pipeline ID selected when doing the sandbox sync
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow



import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.description_set_id import DescriptionSetId
from ...types.workflow_revision import WorkflowRevision


class SaveWorkflowDescriptionOverrideRequestOverrideDescriptions(UniversalBaseModel):
    id: typing.Optional[DescriptionSetId] = pydantic.Field(default=None)
    """
    Server supplied from the {descriptionId} path parameter; compatibility values are accepted but ignored.
    """

    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

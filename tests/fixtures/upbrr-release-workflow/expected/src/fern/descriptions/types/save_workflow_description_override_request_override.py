

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .save_workflow_description_override_request_override_descriptions import (
    SaveWorkflowDescriptionOverrideRequestOverrideDescriptions,
)


class SaveWorkflowDescriptionOverrideRequestOverride(UniversalBaseModel):
    descriptions: SaveWorkflowDescriptionOverrideRequestOverrideDescriptions
    group_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupKey"),
        pydantic.Field(
            alias="groupKey",
            description="Server supplied from the {groupKey} path parameter; compatibility values are accepted but ignored.",
        ),
    ] = None
    """
    Server supplied from the {groupKey} path parameter; compatibility values are accepted but ignored.
    """

    source: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

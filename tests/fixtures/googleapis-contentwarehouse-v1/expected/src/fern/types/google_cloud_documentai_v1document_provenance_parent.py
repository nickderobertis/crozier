

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1DocumentProvenanceParent(UniversalBaseModel):
    """
    The parent element the current element is based on. Used for referencing/aligning, removal and replacement operations.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The id of the parent provenance.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of the parent item in the corresponding item list (eg. list of entities, properties within entities, etc.) in the parent revision.
    """

    revision: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of the index into current revision's parent_ids list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

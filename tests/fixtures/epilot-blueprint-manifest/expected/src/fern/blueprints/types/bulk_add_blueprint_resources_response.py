

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ...types.blueprint_resource import BlueprintResource
from ...types.formatted_error import FormattedError
from ...types.skipped_blueprint_resource import SkippedBlueprintResource


class BulkAddBlueprintResourcesResponse(UniversalBaseModel):
    resources: typing.Optional[typing.List[BlueprintResource]] = None
    skipped: typing.Optional[typing.List[SkippedBlueprintResource]] = pydantic.Field(default=None)
    """
    Resources that were dropped during enrichment instead of being added
    """

    errors: typing.Optional[typing.List[FormattedError]] = pydantic.Field(default=None)
    """
    Non-fatal dependency extraction failures encountered while enriching, deduplicated and capped. The listed resources were still added; some of their dependencies may be missing.
    """

    total_errors: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total distinct dependency errors, before the cap applied to `errors`
    """

    errors_truncated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether `errors` omits some of the distinct errors counted by `total_errors`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(BulkAddBlueprintResourcesResponse)

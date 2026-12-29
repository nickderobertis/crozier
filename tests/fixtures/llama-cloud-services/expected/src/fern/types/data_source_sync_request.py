

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DataSourceSyncRequest(UniversalBaseModel):
    """
    Request model for syncing pipeline data sources.

    Notes:
    - This endpoint pulls from the 3p data source and parses.
    - We accept pipeline_file_ids for now because callers (e.g. add_files_to_pipeline)
      often have these IDs handy. Internally we map them to external IDs to filter
      the reader, which enumerates by external ID.
    - Likely to evolve to take external IDs directly; keeping this for convenience.
    """

    pipeline_file_ids: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow

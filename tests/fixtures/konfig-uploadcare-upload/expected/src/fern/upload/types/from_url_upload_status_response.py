

import typing

from ...types.file_upload_info_error_status import FileUploadInfoErrorStatus
from ...types.file_upload_info_progress_status import FileUploadInfoProgressStatus
from ...types.file_upload_info_success_status import FileUploadInfoSuccessStatus
from ...types.file_upload_info_unknown_status import FileUploadInfoUnknownStatus
from ...types.file_upload_info_waiting_status import FileUploadInfoWaitingStatus

FromUrlUploadStatusResponse = typing.Union[
    FileUploadInfoWaitingStatus,
    FileUploadInfoProgressStatus,
    FileUploadInfoSuccessStatus,
    FileUploadInfoErrorStatus,
    FileUploadInfoUnknownStatus,
]

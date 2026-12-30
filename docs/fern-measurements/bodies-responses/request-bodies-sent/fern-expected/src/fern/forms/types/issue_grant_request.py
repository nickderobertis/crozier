

import typing

from .issue_grant_request_code import IssueGrantRequestCode
from .issue_grant_request_renewal import IssueGrantRequestRenewal

IssueGrantRequest = typing.Union[IssueGrantRequestCode, IssueGrantRequestRenewal]



import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.protected_branch_pull_request_review import ProtectedBranchPullRequestReview
from .types.update_pull_request_review_protection_request_bypass_pull_request_allowances import (
    UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances,
)
from .types.update_pull_request_review_protection_request_dismissal_restrictions import (
    UpdatePullRequestReviewProtectionRequestDismissalRestrictions,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProtectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def update_pull_request_review_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        dismissal_restrictions: typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions] = OMIT,
        dismiss_stale_reviews: typing.Optional[bool] = OMIT,
        require_code_owner_reviews: typing.Optional[bool] = OMIT,
        required_approving_review_count: typing.Optional[int] = OMIT,
        require_last_push_approval: typing.Optional[bool] = OMIT,
        bypass_pull_request_allowances: typing.Optional[
            UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProtectedBranchPullRequestReview]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Updating pull request review enforcement requires admin or owner permissions to the repository and branch protection to be enabled.

        **Note**: Passing new arrays of `users` and `teams` replaces their previous values.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        dismissal_restrictions : typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions]
            Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.

        dismiss_stale_reviews : typing.Optional[bool]
            Set to `true` if you want to automatically dismiss approving reviews when someone pushes a new commit.

        require_code_owner_reviews : typing.Optional[bool]
            Blocks merging pull requests until [code owners](https://docs.github.com/enterprise-server@3.9/articles/about-code-owners/) have reviewed.

        required_approving_review_count : typing.Optional[int]
            Specifies the number of reviewers required to approve pull requests. Use a number between 1 and 6 or 0 to not require reviewers.

        require_last_push_approval : typing.Optional[bool]
            Whether the most recent push must be approved by someone other than the person who pushed it. Default: `false`

        bypass_pull_request_allowances : typing.Optional[UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances]
            Allow specific users, teams, or apps to bypass pull request requirements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProtectedBranchPullRequestReview]
            Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/branches/{encode_path_param(branch)}/protection/required_pull_request_reviews",
            method="PATCH",
            json={
                "dismissal_restrictions": convert_and_respect_annotation_metadata(
                    object_=dismissal_restrictions,
                    annotation=UpdatePullRequestReviewProtectionRequestDismissalRestrictions,
                    direction="write",
                ),
                "dismiss_stale_reviews": dismiss_stale_reviews,
                "require_code_owner_reviews": require_code_owner_reviews,
                "required_approving_review_count": required_approving_review_count,
                "require_last_push_approval": require_last_push_approval,
                "bypass_pull_request_allowances": convert_and_respect_annotation_metadata(
                    object_=bypass_pull_request_allowances,
                    annotation=UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances,
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProtectedBranchPullRequestReview,
                    parse_obj_as(
                        type_=ProtectedBranchPullRequestReview,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawProtectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def update_pull_request_review_protection(
        self,
        owner: str,
        repo: str,
        branch: str,
        *,
        dismissal_restrictions: typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions] = OMIT,
        dismiss_stale_reviews: typing.Optional[bool] = OMIT,
        require_code_owner_reviews: typing.Optional[bool] = OMIT,
        required_approving_review_count: typing.Optional[int] = OMIT,
        require_last_push_approval: typing.Optional[bool] = OMIT,
        bypass_pull_request_allowances: typing.Optional[
            UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProtectedBranchPullRequestReview]:
        """
        Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

        Updating pull request review enforcement requires admin or owner permissions to the repository and branch protection to be enabled.

        **Note**: Passing new arrays of `users` and `teams` replaces their previous values.

        Parameters
        ----------
        owner : str
            The account owner of the repository. The name is not case sensitive.

        repo : str
            The name of the repository without the `.git` extension. The name is not case sensitive.

        branch : str
            The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).

        dismissal_restrictions : typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions]
            Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.

        dismiss_stale_reviews : typing.Optional[bool]
            Set to `true` if you want to automatically dismiss approving reviews when someone pushes a new commit.

        require_code_owner_reviews : typing.Optional[bool]
            Blocks merging pull requests until [code owners](https://docs.github.com/enterprise-server@3.9/articles/about-code-owners/) have reviewed.

        required_approving_review_count : typing.Optional[int]
            Specifies the number of reviewers required to approve pull requests. Use a number between 1 and 6 or 0 to not require reviewers.

        require_last_push_approval : typing.Optional[bool]
            Whether the most recent push must be approved by someone other than the person who pushed it. Default: `false`

        bypass_pull_request_allowances : typing.Optional[UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances]
            Allow specific users, teams, or apps to bypass pull request requirements.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProtectedBranchPullRequestReview]
            Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/branches/{encode_path_param(branch)}/protection/required_pull_request_reviews",
            method="PATCH",
            json={
                "dismissal_restrictions": convert_and_respect_annotation_metadata(
                    object_=dismissal_restrictions,
                    annotation=UpdatePullRequestReviewProtectionRequestDismissalRestrictions,
                    direction="write",
                ),
                "dismiss_stale_reviews": dismiss_stale_reviews,
                "require_code_owner_reviews": require_code_owner_reviews,
                "required_approving_review_count": required_approving_review_count,
                "require_last_push_approval": require_last_push_approval,
                "bypass_pull_request_allowances": convert_and_respect_annotation_metadata(
                    object_=bypass_pull_request_allowances,
                    annotation=UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances,
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProtectedBranchPullRequestReview,
                    parse_obj_as(
                        type_=ProtectedBranchPullRequestReview,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

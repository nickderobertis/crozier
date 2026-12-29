# Reference
## Branches
<details><summary><code>client.branches.<a href="src/fern/branches/client.py#L38-L77">get_branch</a>(...) -> BranchWithProtection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The Get Branch endpoint retrieves detailed information about a specific branch in a GitHub repository. By making a GET request to /repos/{owner}/{repo}/branches/{branch}, you can access comprehensive data about the branch including its name, commit SHA, protection status, and associated metadata. This operation requires you to provide the repository owner's username, the repository name, and the specific branch name as path parameters. The response includes the branch's latest commit information, protection rules if enabled, and links to related resources. This endpoint is particularly useful for verifying branch existence, checking protection settings, or retrieving the current commit reference before performing operations like merges or deployments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.branches.get_branch(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.branches.<a href="src/fern/branches/client.py#L79-L118">get_branch_protection</a>(...) -> BranchProtection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.branches.get_branch_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.branches.<a href="src/fern/branches/client.py#L120-L269">update_branch_protection</a>(...) -> ProtectedBranch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Protecting a branch requires admin or owner permissions to the repository.

**Note**: Passing new arrays of `users` and `teams` replaces their previous values.

**Note**: The list of users, apps, and teams in total is limited to 100 items.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.branches import UpdateBranchProtectionRequestRequiredStatusChecks, UpdateBranchProtectionRequestRequiredPullRequestReviews, UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions, UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances, UpdateBranchProtectionRequestRestrictions

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.branches.update_branch_protection(
    owner="owner",
    repo="repo",
    branch="branch",
    required_status_checks=UpdateBranchProtectionRequestRequiredStatusChecks(
        strict=True,
        contexts=[
            "continuous-integration/travis-ci"
        ],
    ),
    enforce_admins=True,
    required_pull_request_reviews=UpdateBranchProtectionRequestRequiredPullRequestReviews(
        dismissal_restrictions=UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions(
            users=[
                "octocat"
            ],
            teams=[
                "justice-league"
            ],
        ),
        dismiss_stale_reviews=True,
        require_code_owner_reviews=True,
        required_approving_review_count=2,
        require_last_push_approval=True,
        bypass_pull_request_allowances=UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances(
            users=[
                "octocat"
            ],
            teams=[
                "justice-league"
            ],
        ),
    ),
    restrictions=UpdateBranchProtectionRequestRestrictions(
        users=[
            "octocat"
        ],
        teams=[
            "justice-league"
        ],
        apps=[
            "super-ci"
        ],
    ),
    required_linear_history=True,
    allow_force_pushes=True,
    allow_deletions=True,
    block_creations=True,
    required_conversation_resolution=True,
    lock_branch=True,
    allow_fork_syncing=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**required_status_checks:** `UpdateBranchProtectionRequestRequiredStatusChecks` — Require status checks to pass before merging. Set to `null` to disable.
    
</dd>
</dl>

<dl>
<dd>

**enforce_admins:** `bool` — Enforce all configured restrictions for administrators. Set to `true` to enforce required status checks for repository administrators. Set to `null` to disable.
    
</dd>
</dl>

<dl>
<dd>

**required_pull_request_reviews:** `UpdateBranchProtectionRequestRequiredPullRequestReviews` — Require at least one approving review on a pull request, before merging. Set to `null` to disable.
    
</dd>
</dl>

<dl>
<dd>

**restrictions:** `UpdateBranchProtectionRequestRestrictions` — Restrict who can push to the protected branch. User, app, and team `restrictions` are only available for organization-owned repositories. Set to `null` to disable.
    
</dd>
</dl>

<dl>
<dd>

**required_linear_history:** `typing.Optional[bool]` — Enforces a linear commit Git history, which prevents anyone from pushing merge commits to a branch. Set to `true` to enforce a linear commit history. Set to `false` to disable a linear commit Git history. Your repository must allow squash merging or rebase merging before you can enable a linear commit history. Default: `false`. For more information, see "[Requiring a linear commit history](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/requiring-a-linear-commit-history)" in the GitHub Help documentation.
    
</dd>
</dl>

<dl>
<dd>

**allow_force_pushes:** `typing.Optional[bool]` — Permits force pushes to the protected branch by anyone with write access to the repository. Set to `true` to allow force pushes. Set to `false` or `null` to block force pushes. Default: `false`. For more information, see "[Enabling force pushes to a protected branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/enabling-force-pushes-to-a-protected-branch)" in the GitHub Help documentation."
    
</dd>
</dl>

<dl>
<dd>

**allow_deletions:** `typing.Optional[bool]` — Allows deletion of the protected branch by anyone with write access to the repository. Set to `false` to prevent deletion of the protected branch. Default: `false`. For more information, see "[Enabling force pushes to a protected branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/enabling-force-pushes-to-a-protected-branch)" in the GitHub Help documentation.
    
</dd>
</dl>

<dl>
<dd>

**block_creations:** `typing.Optional[bool]` — If set to `true`, the `restrictions` branch protection settings which limits who can push will also block pushes which create new branches, unless the push is initiated by a user, team, or app which has the ability to push. Set to `true` to restrict new branch creation. Default: `false`.
    
</dd>
</dl>

<dl>
<dd>

**required_conversation_resolution:** `typing.Optional[bool]` — Requires all conversations on code to be resolved before a pull request can be merged into a branch that matches this rule. Set to `false` to disable. Default: `false`.
    
</dd>
</dl>

<dl>
<dd>

**lock_branch:** `typing.Optional[bool]` — Whether to set the branch as read-only. If this is true, users will not be able to push to the branch. Default: `false`.
    
</dd>
</dl>

<dl>
<dd>

**allow_fork_syncing:** `typing.Optional[bool]` — Whether users can pull changes from upstream when the branch is locked. Set to `true` to allow fork syncing. Set to `false` to prevent fork syncing. Default: `false`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.branches.<a href="src/fern/branches/client.py#L271-L309">delete_branch_protection</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.branches.delete_branch_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.branches.<a href="src/fern/branches/client.py#L311-L368">rename_branch</a>(...) -> BranchWithProtection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renames a branch in a repository.

**Note:** Although the API responds immediately, the branch rename process might take some extra time to complete in the background. You won't be able to push to the old branch name while the rename process is in progress. For more information, see "[Renaming a branch](https://docs.github.com/enterprise-server@3.9/github/administering-a-repository/renaming-a-branch)".

The authenticated user must have push access to the branch. If the branch is the default branch, the authenticated user must also have admin or owner permissions.

In order to rename the default branch, fine-grained access tokens also need the `administration:write` repository permission.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.branches.rename_branch(
    owner="owner",
    repo="repo",
    branch="branch",
    new_name="my_renamed_branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**new_name:** `str` — The new name of the branch.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Administrative
<details><summary><code>client.administrative.<a href="src/fern/administrative/client.py#L26-L65">get_admin_branch_protection</a>(...) -> ProtectedBranchAdminEnforced</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.administrative.get_admin_branch_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.administrative.<a href="src/fern/administrative/client.py#L67-L108">set_admin_branch_protection</a>(...) -> ProtectedBranchAdminEnforced</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Adding admin enforcement requires admin or owner permissions to the repository and branch protection to be enabled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.administrative.set_admin_branch_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.administrative.<a href="src/fern/administrative/client.py#L110-L152">delete_admin_branch_protection</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Removing admin enforcement requires admin or owner permissions to the repository and branch protection to be enabled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.administrative.delete_admin_branch_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Get
<details><summary><code>client.get.<a href="src/fern/get/client.py#L26-L67">pull_request_review_protection</a>(...) -> ProtectedBranchPullRequestReview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.get.pull_request_review_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Delete
<details><summary><code>client.delete.<a href="src/fern/delete/client.py#L25-L65">pull_request_review_protection</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.delete.pull_request_review_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Protections
<details><summary><code>client.protections.<a href="src/fern/protections/client.py#L35-L139">update_pull_request_review_protection</a>(...) -> ProtectedBranchPullRequestReview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Updating pull request review enforcement requires admin or owner permissions to the repository and branch protection to be enabled.

**Note**: Passing new arrays of `users` and `teams` replaces their previous values.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.protections import UpdatePullRequestReviewProtectionRequestDismissalRestrictions, UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.protections.update_pull_request_review_protection(
    owner="owner",
    repo="repo",
    branch="branch",
    dismissal_restrictions=UpdatePullRequestReviewProtectionRequestDismissalRestrictions(
        users=[
            "octocat"
        ],
        teams=[
            "justice-league"
        ],
        apps=[
            "octoapp"
        ],
    ),
    dismiss_stale_reviews=True,
    require_code_owner_reviews=True,
    required_approving_review_count=2,
    require_last_push_approval=True,
    bypass_pull_request_allowances=UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances(
        users=[
            "octocat"
        ],
        teams=[
            "justice-league"
        ],
        apps=[
            "octoapp"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**dismissal_restrictions:** `typing.Optional[UpdatePullRequestReviewProtectionRequestDismissalRestrictions]` — Specify which users, teams, and apps can dismiss pull request reviews. Pass an empty `dismissal_restrictions` object to disable. User and team `dismissal_restrictions` are only available for organization-owned repositories. Omit this parameter for personal repositories.
    
</dd>
</dl>

<dl>
<dd>

**dismiss_stale_reviews:** `typing.Optional[bool]` — Set to `true` if you want to automatically dismiss approving reviews when someone pushes a new commit.
    
</dd>
</dl>

<dl>
<dd>

**require_code_owner_reviews:** `typing.Optional[bool]` — Blocks merging pull requests until [code owners](https://docs.github.com/enterprise-server@3.9/articles/about-code-owners/) have reviewed.
    
</dd>
</dl>

<dl>
<dd>

**required_approving_review_count:** `typing.Optional[int]` — Specifies the number of reviewers required to approve pull requests. Use a number between 1 and 6 or 0 to not require reviewers.
    
</dd>
</dl>

<dl>
<dd>

**require_last_push_approval:** `typing.Optional[bool]` — Whether the most recent push must be approved by someone other than the person who pushed it. Default: `false`
    
</dd>
</dl>

<dl>
<dd>

**bypass_pull_request_allowances:** `typing.Optional[UpdatePullRequestReviewProtectionRequestBypassPullRequestAllowances]` — Allow specific users, teams, or apps to bypass pull request requirements.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Commits
<details><summary><code>client.commits.<a href="src/fern/commits/client.py#L26-L71">get_commit_signature_protection</a>(...) -> ProtectedBranchAdminEnforced</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

When authenticated with admin or owner permissions to the repository, you can use this endpoint to check whether a branch requires signed commits. An enabled status of `true` indicates you must sign commits on this branch. For more information, see [Signing commits with GPG](https://docs.github.com/enterprise-server@3.9/articles/signing-commits-with-gpg) in GitHub Help.

**Note**: You must enable branch protection to require signed commits.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.commits.get_commit_signature_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.commits.<a href="src/fern/commits/client.py#L73-L116">create_commit_signature_protection</a>(...) -> ProtectedBranchAdminEnforced</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

When authenticated with admin or owner permissions to the repository, you can use this endpoint to require signed commits on a branch. You must enable branch protection to require signed commits.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.commits.create_commit_signature_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.commits.<a href="src/fern/commits/client.py#L118-L160">delete_commit_signature_protection</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

When authenticated with admin or owner permissions to the repository, you can use this endpoint to disable required signed commits on a branch. You must enable branch protection to require signed commits.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.commits.delete_commit_signature_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Checks
<details><summary><code>client.checks.<a href="src/fern/checks/client.py#L32-L71">get_status_checks_protection</a>(...) -> StatusCheckPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.checks.get_status_checks_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.checks.<a href="src/fern/checks/client.py#L73-L113">remove_status_check_protection</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.checks.remove_status_check_protection(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.checks.<a href="src/fern/checks/client.py#L115-L176">update_status_check_protection</a>(...) -> StatusCheckPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Updating required status checks requires admin or owner permissions to the repository and branch protection to be enabled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.checks.update_status_check_protection(
    owner="owner",
    repo="repo",
    branch="branch",
    strict=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**strict:** `typing.Optional[bool]` — Require branches to be up to date before merging.
    
</dd>
</dl>

<dl>
<dd>

**contexts:** `typing.Optional[typing.List[str]]` — **Deprecated**: The list of status checks to require in order to merge into this branch. If any of these checks have recently been set by a particular GitHub App, they will be required to come from that app in future for the branch to merge. Use `checks` instead of `contexts` for more fine-grained control.
    
</dd>
</dl>

<dl>
<dd>

**checks:** `typing.Optional[typing.List[UpdateStatusCheckProtectionRequestChecksItem]]` — The list of status checks to require in order to merge into this branch.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.checks.<a href="src/fern/checks/client.py#L178-L232">set_status_check_contexts</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.checks import SetStatusCheckContextsRequestBodyContexts

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.checks.set_status_check_contexts(
    owner="owner",
    repo="repo",
    branch="branch",
    request=SetStatusCheckContextsRequestBodyContexts(
        contexts=[
            "continuous-integration/travis-ci"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetStatusCheckContextsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.checks.<a href="src/fern/checks/client.py#L234-L288">remove_status_check_contexts</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.checks import RemoveStatusCheckContextsRequestBodyContexts

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.checks.remove_status_check_contexts(
    owner="owner",
    repo="repo",
    branch="branch",
    request=RemoveStatusCheckContextsRequestBodyContexts(
        contexts=[
            "continuous-integration/jenkins"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `RemoveStatusCheckContextsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## All
<details><summary><code>client.all_.<a href="src/fern/all_/client.py#L25-L64">get_all_status_check_contexts</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.all_.get_all_status_check_contexts(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Add
<details><summary><code>client.add.<a href="src/fern/add/client.py#L29-L86">status_check_contexts</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.add import AddStatusCheckContextsRequestBodyContexts

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.add.status_check_contexts(
    owner="owner",
    repo="repo",
    branch="branch",
    request=AddStatusCheckContextsRequestBodyContexts(
        contexts=[
            "continuous-integration/travis-ci",
            "continuous-integration/jenkins"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddStatusCheckContextsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access
<details><summary><code>client.access.<a href="src/fern/access/client.py#L41-L84">get_access_restrictions</a>(...) -> BranchRestrictionPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Lists who has access to this protected branch.

**Note**: Users, apps, and teams `restrictions` are only available for organization-owned repositories.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.get_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L86-L126">delete_access_restrictions</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Disables the ability to restrict who can push to this branch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.delete_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L128-L171">get_apps_with_access_to_the_protected_branch</a>(...) -> typing.List[Integration]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Lists the GitHub Apps that have push access to this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.get_apps_with_access_to_the_protected_branch(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L173-L229">add_app_access_restrictions</a>(...) -> typing.List[Integration]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Grants the specified apps push access for this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import AddAppAccessRestrictionsRequestBodyApps

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.add_app_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=AddAppAccessRestrictionsRequestBodyApps(
        apps=[
            "octoapp"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddAppAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L231-L287">set_app_access_restrictions</a>(...) -> typing.List[Integration]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Replaces the list of apps that have push access to this branch. This removes all apps that previously had push access and grants push access to the new list of apps. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import SetAppAccessRestrictionsRequestBodyApps

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.set_app_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=SetAppAccessRestrictionsRequestBodyApps(
        apps=[
            "octoapp"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetAppAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L289-L345">remove_app_access_restrictions</a>(...) -> typing.List[Integration]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Removes the ability of an app to push to this branch. Only GitHub Apps that are installed on the repository and that have been granted write access to the repository contents can be added as authorized actors on a protected branch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import RemoveAppAccessRestrictionsRequestBodyApps

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.remove_app_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=RemoveAppAccessRestrictionsRequestBodyApps(
        apps=[
            "my-app"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `RemoveAppAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L347-L390">get_teams_with_access_to_the_protected_branch</a>(...) -> typing.List[Team]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Lists the teams who have push access to this branch. The list includes child teams.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.get_teams_with_access_to_the_protected_branch(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L392-L448">add_team_access_restrictions</a>(...) -> typing.List[Team]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Grants the specified teams push access for this branch. You can also give push access to child teams.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import AddTeamAccessRestrictionsRequestBodyTeams

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.add_team_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=AddTeamAccessRestrictionsRequestBodyTeams(
        teams=[
            "justice-league"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddTeamAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L450-L506">set_team_access_restrictions</a>(...) -> typing.List[Team]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Replaces the list of teams that have push access to this branch. This removes all teams that previously had push access and grants push access to the new list of teams. Team restrictions include child teams.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import SetTeamAccessRestrictionsRequestBodyTeams

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.set_team_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=SetTeamAccessRestrictionsRequestBodyTeams(
        teams=[
            "justice-league"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetTeamAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L508-L564">remove_team_access_restrictions</a>(...) -> typing.List[Team]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Removes the ability of a team to push to this branch. You can also remove push access for child teams.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import RemoveTeamAccessRestrictionsRequestBodyTeams

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.remove_team_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=RemoveTeamAccessRestrictionsRequestBodyTeams(
        teams=[
            "octocats"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `RemoveTeamAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L566-L609">get_users_with_access_to_the_protected_branch</a>(...) -> typing.List[SimpleUser]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Lists the people who have push access to this branch.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.get_users_with_access_to_the_protected_branch(
    owner="owner",
    repo="repo",
    branch="branch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L611-L671">add_user_access_restrictions</a>(...) -> typing.List[SimpleUser]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Grants the specified people push access for this branch.

| Type    | Description                                                                                                                   |
| - | -- |
| `array` | Usernames for people who can have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import AddUserAccessRestrictionsRequestBodyUsers

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.add_user_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=AddUserAccessRestrictionsRequestBodyUsers(
        users=[
            "octocat"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddUserAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L673-L733">set_user_access_restrictions</a>(...) -> typing.List[SimpleUser]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Replaces the list of people that have push access to this branch. This removes all people that previously had push access and grants push access to the new list of people.

| Type    | Description                                                                                                                   |
| - | -- |
| `array` | Usernames for people who can have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import SetUserAccessRestrictionsRequestBodyUsers

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.set_user_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=SetUserAccessRestrictionsRequestBodyUsers(
        users=[
            "octocat"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `SetUserAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.<a href="src/fern/access/client.py#L735-L796">remove_user_access_restrictions</a>(...) -> typing.List[SimpleUser]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. For more information, see [GitHub's products](https://docs.github.com/enterprise-server@3.9/github/getting-started-with-github/githubs-products) in the GitHub Help documentation.

Removes the ability of a user to push to this branch.

| Type    | Description                                                                                                                                   |
| - |
|
| `array` | Usernames of the people who should no longer have push access. **Note**: The list of users, apps, and teams in total is limited to 100 items. |
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access import RemoveUserAccessRestrictionsRequestBodyUsers

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access.remove_user_access_restrictions(
    owner="owner",
    repo="repo",
    branch="branch",
    request=RemoveUserAccessRestrictionsRequestBodyUsers(
        users=[
            "octocat"
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**owner:** `str` — The account owner of the repository. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the `.git` extension. The name is not case sensitive.
    
</dd>
</dl>

<dl>
<dd>

**branch:** `str` — The name of the branch. Cannot contain wildcard characters. To use wildcard characters in branch names, use [the GraphQL API](https://docs.github.com/enterprise-server@3.9/graphql).
    
</dd>
</dl>

<dl>
<dd>

**request:** `RemoveUserAccessRestrictionsRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>


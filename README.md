#Bitbucket backup

[![Build Status](https://travis-ci.org/samkuehn/bitbucket-backup.svg?branch=master)](https://travis-ci.org/samkuehn/bitbucket-backup)

## Description
This python script will backup all of your Bitbucket repos (both mercurial and git) locally.
If the repository does not exist locally the repo will be cloned to the <local_backup_location>.
If the repo does exist locally an `hg pull` will be run for mercurial repos,
an `git remote update` will be run for git repos.

## Installation

```bash
pip install https://github.com/samkuehn/bitbucket-backup/archive/master.zip
```

## Quickstart
```bash
bitbucket-backup [-u <bitbucket_username>] [-e <atlassian_email>] [-p <api_token>]
  [-l <local_backup_location>] [-t <bitbucket_team>] [-a] [-v] [-q] [-c] [--http] [--skip-password] [--mirror]
  [--prune] [--fetchlfs]
```
Email/API token are needed to access the Bitbucket api to get a repo listing.
By default they are not used to do the clone/update.
Clone/update requires that your ssh keys have been uploaded to Bitbucket
(or pass `--http` to clone over HTTPS using the API token).

You can backup a team's repositories instead of your own by supplying the optional `-t` parameter.

## API tokens
Bitbucket app passwords stopped working in June 2026; scoped API tokens replace them.
Create one at <https://id.atlassian.com/manage-profile/security/api-tokens>
("Create API token with scopes", app: Bitbucket) with at least the
`read:repository:bitbucket` scope.

Note that API calls authenticate with your Atlassian account **email** (`-e`),
not your Bitbucket username, plus the token (`-p`).

## Requirements

You do need to have your ssh keys uploaded for the computer that you are running the backup on.

## Additional notes
I am hosting this on GitHub because I believe it is superior for public repos (I understand the irony).

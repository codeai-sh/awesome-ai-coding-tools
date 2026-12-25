# Contributing to Awesome AI Coding Tools

Thanks for helping keep this list useful. This repository is the public list behind [codeai.sh](https://codeai.sh).

## What belongs here

- The tool writes, edits, reviews or runs code with AI: a terminal agent, an AI editor, an IDE extension, an agent app, a cloud agent or app builder, or an AI code review tool.
- It is publicly available today: a download, a public repository, or a sign-up page that works. Waitlists and private betas are not listed.
- It has a public page that states what it costs, or that it is free.
- One entry per tool. No duplicates, affiliate links, URL shorteners or tracking parameters.
- General chat assistants, model APIs and prompt collections are out of scope.

## How entries are written

We write every profile ourselves from the maker's public pages: price, models, licence, platforms and status. Each profile on codeai.sh shows the pages we read and the date we read them. So a submission only needs the name, the link and one factual sentence. Please leave out words such as "best", "fastest" or "leading".

## Add a tool by pull request

1. Fork this repository and create a branch.
2. Add your entry to the right category in `README.md`, in alphabetical order, using this format:

   ```md
   - [Name](https://example.com) - One factual sentence describing what it does.
   ```

3. Categories currently used: Terminal agents, AI editors, IDE extensions, Agent apps, Cloud agents and app builders, AI code review.
4. Open a pull request using the template and complete the checklist. We add the maker, price, licence and the codeai.sh profile link when the profile is published.

## Add a tool by issue

Prefer not to open a pull request? Use the [submission form](https://github.com/codeai-sh/awesome-ai-coding-tools/issues/new?template=submit.yml) with the name, URL, category and a one-line description. You can also submit on [codeai.sh/submit](https://codeai.sh/submit).

## Correct a listing

Open an issue with the tool name, the value that is wrong, and a link to the maker's page that shows the right one. Makers and users are both welcome to do this. We do not change facts without a public source.

## The badge

Listing is free. The badge is optional and does not change a listing, its position or how fast it is reviewed. There are no paid placements and no affiliate links.

<p>
  <img src="badges/listed-light.svg" alt="Listed on codeai.sh" width="126" height="38">
  &nbsp;&nbsp;
  <img src="badges/listed-dark.svg" alt="Listed on codeai.sh" width="126" height="38">
</p>

```md
<a href="https://codeai.sh">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/codeai-sh/awesome-ai-coding-tools/main/badges/listed-dark.svg">
    <img alt="Listed on codeai.sh" src="https://raw.githubusercontent.com/codeai-sh/awesome-ai-coding-tools/main/badges/listed-light.svg" width="126" height="38">
  </picture>
</a>
```

## Automated check

Every pull request is checked by [`scripts/check_submission.py`](scripts/check_submission.py), always in the version on `main`. A submission may:

- change only `README.md`, and only add lines: up to 5 new entries, each under one of the six categories,
- use the one-line format above, in plain text, with an `https://` link that has no parameters,
- name a tool that is not already on the list.

The result on the pull request says what to fix. To change or remove an existing entry, please open an issue.

## Review

We read every submission. A tool is added once its profile is written and checked, which is also when it appears on codeai.sh. We may decline tools that are out of scope, not publicly available, or that we cannot verify from public pages.

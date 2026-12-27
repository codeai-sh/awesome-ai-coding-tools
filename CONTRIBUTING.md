# Contributing to the CodeAI directory

Thanks for helping keep this list useful. This repository is the public list behind [codeai.sh](https://codeai.sh).

**Add our badge to any public page on your official website or docs domain (for example a docs page, a partners or about page, or the footer; a GitHub README alone does not qualify) before you submit, to get a faster, free review (Verified Fast-Track).** Make sure the badge is live first, and include the address of that page so we can check it.

Standard review stays open as a second path: tools from established official vendors, and open-source tools with 500 or more GitHub stars, can be submitted without a badge.

Every approved listing gets its own page on codeai.sh with a direct, dofollow link to your website or project page. Listing is free. There are no paid placements and no affiliate links. The badge does not change what a listing says or where it appears.

## What belongs here

- It is an actual AI tool, app or site that people can use, or a service that people build AI apps with. It fits one of the categories below.
- It is publicly available today: a download, a public repository, or a sign-up page that works. Waitlists and private betas are not listed.
- It has a public page that states what it costs, or that it is free.
- One entry per tool. No duplicates, affiliate links, URL shorteners or tracking parameters.
- Directories, launch boards, competing lists and prompt collections are out of scope.

## Rules for new submissions

These are for new submissions. Nothing already listed is removed because of them.

1. **A real website on its own domain.** Temporary, preview or free hosting addresses (for example workers.dev, vercel.app, netlify.app or lovable.app) do not count. Two exceptions for open source: project docs on GitHub Pages or Read the Docs count, and so does any project with 100 or more GitHub stars.
2. **A named person or company behind it,** with a contact that works.
3. **A privacy policy,** if it has accounts or handles user data.
4. **A clear licence,** if it is open source.
5. **It works when we test it.** If it needs a login, we need a test account. Ask us how to send it, and never post a password in a public issue or pull request.
6. **No crypto trading, wallet or token products,** unless they come from an established, named company.
7. **No copies, thin wrappers or bulk submissions.**
8. **The badge gets you a faster review, not automatic approval.** The page that shows it cannot be on a temporary or preview address.
9. **Without the badge, it needs 500 or more GitHub stars,** or has to come from an established official vendor.

## How entries are written

We write every profile ourselves from the maker's public pages: price, models, licence, platforms and status. Each profile on codeai.sh shows the pages we read and the date we read them. So a submission only needs the name, the link and one factual sentence. Please leave out words such as "best", "fastest" or "leading".

## Add a tool by pull request

1. Fork this repository and create a branch.
2. Add your entry to the right category in `README.md`, in alphabetical order, using this format:

   ```md
   - [Name](https://example.com) - One factual sentence describing what it does.
   ```

3. Categories currently used: Terminal agents, AI editors, IDE extensions, Agent apps, Cloud agents and app builders, AI code review, Hosting for AI apps, Databases for AI apps, Model APIs and local model runners, AI agent frameworks, LLM monitoring and evaluation tools, AI testing tools, AI documentation tools, AI assistants, AI research and search tools, AI image generators, AI video tools, AI voice and music tools, AI writing tools, AI design and website tools, AI meeting assistants, AI automation tools, AI productivity tools, AI marketing and SEO tools, AI data analysis tools, AI customer support tools, AI sales tools.
4. Open a pull request using the template and complete the checklist, with the address of the page that shows the badge. We add the maker, price, licence and the codeai.sh profile link when the profile is published.

## Add a tool by issue

Prefer not to open a pull request? Use the [submission form](https://github.com/codeai-sh/top-ai-tools-directory/issues/new?template=submit.yml) with the name, URL, category, a one-line description and the address of the page that shows the badge. You can also submit on [codeai.sh/submit](https://codeai.sh/submit).

## Correct a listing

Open an issue with the tool name, the value that is wrong, and a link to the maker's page that shows the right one. Makers and users are both welcome to do this. We do not change facts without a public source.

## The badge

Put it on any public page of your official website or docs, for example the footer. A GitHub README on its own does not count, because we need to see that you own the site. Please keep the badge on that page after your tool is listed.

<p>
  <img src="badges/listed-light.svg" alt="Listed on codeai.sh" width="126" height="38">
  &nbsp;&nbsp;
  <img src="badges/listed-dark.svg" alt="Listed on codeai.sh" width="126" height="38">
</p>

```md
<a href="https://codeai.sh">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://codeai.sh/badges/listed-dark.svg">
    <img alt="Listed on codeai.sh" src="https://codeai.sh/badges/listed-light.svg" width="126" height="38">
  </picture>
</a>
```

## Automated check

Every pull request is checked by [`scripts/check_submission.py`](scripts/check_submission.py), always in the version on `main`. A submission may:

- change only `README.md`, and only add lines: up to 5 new entries, each under one of the categories above,
- use the one-line format above, in plain text, with an `https://` link that has no parameters,
- name a tool that is not already on the list.

The result on the pull request says what to fix. To change or remove an existing entry, please open an issue.

## Review

We read every submission. A tool is added once its profile is written and checked, which is also when it appears on codeai.sh. We may decline tools that are out of scope, not publicly available, or that we cannot verify from public pages.

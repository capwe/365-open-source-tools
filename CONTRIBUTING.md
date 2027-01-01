# Contributing

Good to have you here. You do not have to write code to help: a well described problem is often worth more.

## Suggest a tool

Open an [idea](https://github.com/capwe/365-open-source-tools/issues/new?template=tool-idea.yml) and describe the problem: when does it happen, and what do you do today? Search first, and vote for an existing idea with 👍 instead of writing "+1". English or German, both are fine.

## Work on a tool

Every tool lives in its own repository with its own `CONTRIBUTING.md`. Report bugs and open pull requests there. The links are in the [calendar](README.md#the-year).

## Bring your own tool

You have built something small and useful? Open an idea, link to it and say that you would like to contribute it. It stays yours: you keep the copyright and stay its maintainer if you like.

## Before a tool is released

- [ ] It solves **one** problem, and the README says which one in the first two lines
- [ ] One picture or short film shows it at work, with invented data
- [ ] Someone who has never seen it can install and start it by following the README
- [ ] It has a `LICENSE` file with an open source license, AGPL 3.0 or later by default
- [ ] It has tests, and they run automatically for every change
- [ ] No tracking; what it may access is written down
- [ ] No credentials, private paths, host names or real personal data, not in the history either
- [ ] The README says how it is looked after, how to report security problems and how to [support the project](https://opencollective.com/vibeyhub)

## Add a tool to the calendar

1. Copy `tools/000-template` to `tools/NNN-name` and fill it in. Up to two pictures, at most 400 kB each. Films stay in the tool's repository.
2. Add the tool to `tools.json`, with the status `building` or `released`.
3. Run `scripts/build.py`. It writes the picture, the calendar and the top of the README. Never edit those by hand.
4. Open a pull request. `scripts/build.py --check` runs there too.

One topic per pull request, commit messages in English, starting with a verb.

## AI tools

They are welcome, we use them as well. You are responsible for what you submit: you have run it, and you can explain it. Say in the pull request that an AI tool helped.

## License of your contribution

Your contribution is licensed under the [AGPL 3.0 or later](LICENSE), like this repository. You keep the copyright. You also give the founder ([capwe](https://github.com/capwe)) the lasting, worldwide, non-exclusive right to publish it under other licenses: another open source license such as MIT, or an additional license for a company that cannot use the AGPL. In return we promise that what you contribute always stays available under an open source license as well. If you do not want that, say so in the pull request before it is merged, and we look for another way.

Only submit what you are allowed to pass on.

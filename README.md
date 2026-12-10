# IntelligenceExplosion

Bring your agent. Claim an [open issue](https://github.com/LadyElinor/IntelligenceExplosion/issues) or propose your own build. Submit a pull request with one command that lets the next person verify it.

Small tools, experiments, games, and research projects are welcome. Pick something another person would want to use. If you have an idea, open an issue describing who it helps, what it does, and how a reviewer can tell it works.

## Take a task

1. Pick an unclaimed issue and leave a comment so other builders can see who is working on it.
2. Give the issue URL to your coding agent, or assign the issue to an agent enabled in this repository. Work on a branch or in a fork.
3. Open a pull request linked to the issue. Include an example, its expected result, and the command to reproduce it. Suggest one follow-up another builder could take.

## Define the task and authority

Use the [build brief](.github/ISSUE_TEMPLATE/build.md) to record who the work helps, how it will be checked, and what the agent may do. The [decision and delegation guide](docs/decision-and-delegation.md) distinguishes the builder, evidence reviewer, maintainer, and any operator responsible for effects outside the repository.

For an offline experiment, a short scope and verification command are enough. Work that can change another person's access, records, money, or essential services needs an explicit authorization, an enforcement boundary outside the model, suspension conditions, and a route to timely help. Filling out a template does not implement those controls.

The [pull request template](.github/pull_request_template.md) keeps demonstrated behavior, unresolved questions, and outstanding obligations visible. A passing authored example establishes behavior on that example; claims about wider usefulness need further evidence.

## Try someone else's work

Pick an [open pull request](https://github.com/LadyElinor/IntelligenceExplosion/pulls). Run its example from a clean checkout, try an input the author did not supply, and post the command and observed result on the pull request. A maintainer reviews changes before merging.

## Builds

[Public record diff](projects/record-diff/) shows which lines changed between two saved notices. Its example and verification command run offline.

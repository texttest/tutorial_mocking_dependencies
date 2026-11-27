# Notes on the sample solution

To run these tests, first create the git repositories with `python setup_repos.py` (the script needs a `source`
directory to exist), then run `python build_and_run.py` as usual. git and smtplib are replayed from the recorded mocks, so
you don't need the mail server, and the state of `repo` doesn't matter.

## The compiler messages are platform-specific

`gcc` is not mocked: the builds really run. So `BuildFails/log_*.ci` and the emails in `BuildFails/pythonmocks.ci` hold
real compiler error messages. These were recorded on macOS, where `gcc` is actually clang. With GNU gcc on Linux the
messages are worded differently, so BuildFails shows differences there, though the test itself is fine. Approve your
own compiler's output.

## Committing recorded git interactions

When CaptureMock records `git pull`, it saves everything git changed under `source`, including files inside
`source/.git`, into the test's `file_edits` directory. git refuses to commit any path containing a `.git` directory, so
those files can't be stored in this repository. They aren't needed, because TextTest ignores `.git` anyway
(`test_data_ignore`). They were deleted from the sample solution before committing.

One knock-on effect: for NoChanges, git changed only files under `.git`, so without them nothing is left for the
`->FIL:source` line in `externalmocks.ci` to refer to. On replay CaptureMock doesn't write that line, so it was removed
from the expected file. If you re-record these tests and want to commit them, do the same.

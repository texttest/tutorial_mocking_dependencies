# CI Script

`scripts/automatic_build.py` is a small "continuous integration" script, based on a real one. It updates some code
(a C hello world program) from git. If there are changes, it builds the code on two machines in parallel, and sends an
email if either build fails.

The aim of this exercise is to create repeatable TextTest tests for this hard-to-test script **without making any
changes to it**. Along the way you will learn

* using file-expansion wildcards in config settings
* ignoring certain changes in a directory structure
* more advanced filtering
* using CaptureMock to record what a command-line program (`git`) does, and replay it
* doing the same with a Python standard library module (`smtplib`)
* writing your own fake version of an external program (`ssh`)

This is the hardest exercise in the tutorial, particularly the later steps.

## 0. What you need

* Linux or macOS
* `git`
* a C compiler you can run as `gcc` (on macOS, install the Xcode command line tools with `xcode-select --install`)
* uv, as for the other exercises. `python build_and_run.py` also installs `aiosmtpd`, a small mail server for testing.

## 1. Set up the git repositories

The script updates a git checkout called `source` from a repository called `repo`. Create both by running

    python setup_repos.py

You can run this again at any time to reset them both to the starting state.

## 2. Try out the script

From this folder, run

    python scripts/automatic_build.py

It expects to be run from this folder. There are no updates in `repo`, so it doesn't do much. Note, however,
that it created a timestamped directory under `logs`, containing a file showing what git did.

## 3. Write a test for this behaviour

Start TextTest with `python build_and_run.py` and create a test for when there are no changes. The script updates
`source` from `repo`, so you'll need to add both as test data, as you did in part 1 of the tutorial. `repo` can be
linked with `link_test_path` because we don't expect the script to change it. `source` must be copied with
`copy_test_path`, so each test run gets its own copy to update.

The test fails if you run it again, because the script tells you its timestamped log directory. Filter that out.

## 4. Make the test check the contents of the logs

The test is now repeatable. But the script says it's writing some logs, and we can't see them. Let's check they're
sensible.

Set `create_catalogues:true` in the config file. This gives you a check on all the files the script produces. It
shows a file `src_update` being created in the timestamped log directory, and maybe some git control files being
edited.

* Generalise your timestamp filter so it filters the catalogue file too. You can duplicate it, but it's neater to use
  a file-expansion wildcard in the key name.
* We don't care about git's internal files, so tell TextTest to ignore changes there with `test_data_ignore:.git`.
* Use `collate_file` to make `src_update` part of the test's expected results. You'll need a file expansion here:
  names beginning with "." don't match a plain `*`, so you'll need to give part of the name as well.

## 5. Make the test independent of the state of the git repository

One problem remains. The test relies on `source` being up to date with `repo`, and it will start to fail as soon as
anyone commits to `repo`. Use CaptureMock to record the interaction with the `git` program, as you did with `date`
in the current time exercise. Check the recorded `externalmocks` file looks sensible. You'll need to filter the
sandbox directory too: look up `{INTERNAL writedir}` in the documentation on filtering.

You now have a solid test for the case where there are no changes in git!

## 6. Create tests that actually trigger a build

First, investigate what the script does in this case outside TextTest, so you understand what you're testing. In a
second terminal, start a mail server that just prints each email it receives:

    uv run python -m aiosmtpd -n

Then trigger a change: edit `repo/main.c`, commit it with

    git -C repo commit -am "change"

and run `python scripts/automatic_build.py` again. The local build should succeed. The remote one should fail,
because there is no machine called `my_other_machine`. An email should appear in the mail server's terminal.

Running the script updated `source` for real, so to create a test you need to commit another change to `repo` first.
Then create the test. TextTest copies `source` before each test run and the update happens on the copy, so you can run
the test repeatedly without more commits.

Record the `git` interaction as in step 5, so the test is protected from future commits too. Note that CaptureMock
also captures the change git made to `main.c`, and replays it even when it isn't running git for real. If the
"Build on ..." lines come out in a different order on different runs, look up `unordered_text`.

When this test works, commit a change to `repo` that breaks the compilation (for example, delete a semicolon), and
create a test where the build fails in the same way.

You should now have 3 repeatable tests, congratulations! If you get in a mess with the repositories, rerun
`python setup_repos.py`. Tests you have already recorded don't need the repositories any more.

## 7. Stop sending real emails, but check them

Each time the build fails, the script tries to send an email. We don't want to send these for real when testing, but
we do want to check that they're sent correctly. This is even more important if the real mail sending is broken.

Without the mail server running, the tests crash. They depend on the mail server just as they depended on git.
Fix this by intercepting the `smtplib` module in a `[python]` section of `capturemockrc.ci`, as you did with `requests`
in the pet store exercise.

You want to record the email sending now, but you don't want to have to set up the git repositories and record the
git interactions again. So this time, with the mail server running, run with `python build_and_run.py -rectraffic 2` to use
CaptureMock's "Mixed Mode" (it's on the Running tab in the GUI). Mixed Mode replays what you have already recorded and
records what you haven't. Check the recorded emails look right. From now on the tests no longer need the mail server.

## 8. Simulate the remote build

The remote build always fails, because it uses `ssh` to reach a machine that doesn't exist.

Write a fake `ssh` program and add it to the tests as test data, as described in the TextTest documentation on
mocking. TextTest always puts the test's sandbox directory first on PATH, so the script will find your fake `ssh`
instead of the real one. Write it in any language you like, and remember to make it executable (`chmod +x ssh`).

Your fake `ssh` should probably say which machine it is supposed to be running on, then run the build locally. Pass on
the exit code, because the CI script uses it. If you haven't already, collate the remote build log too, so you can see
the text your fake writes out.

Now the remote build in your build-succeeds test should succeed too, and that test should no longer send an email.
Record it again.

## 9. Make the tests work for other people

Look at your recorded `pythonmocks` files. The email addresses come from the environment variable `USER`, so your
tests would fail for anyone with a different user name. Fix this, for example by setting `USER` for the tests in an
`environment.ci` file containing the line

    USER:ci_user

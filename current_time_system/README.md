# Current Time using System

This Python script calls the system command `date` twice and prints the time in UTC and in the machine's local
time zone. It only works on Linux/macOS.

Its output changes every minute, so it is hard to test. In this exercise you will use CaptureMock to record what
`date` returns and replay it, so the test gives the same result whenever you run it.

## 1. Look at the program

Run it a couple of times and read the code:

    python current_time_system.py

Note that all the program does is repackage the output of `date`.

## 2. Create a test and see it fail

Start TextTest from this folder:

    python build_and_run.py

There are no tests yet, so TextTest says "no tests matching the selection criteria found". Create a test called "Test": make a directory `Test` in this folder and add the
line `Test` to `testsuite.timesys` (or use "Add Test" in the GUI). Run it again and approve the result. Wait a minute and run it again: it fails,
because the time has changed.

You could use `run_dependent_text` to filter out the times, but then the test would no longer check anything
useful. Instead you want to control what `date` returns.

## 3. Tell CaptureMock to intercept `date`

The config file already contains `import_config_file:capturemock_config`, which enables CaptureMock. Open the empty
file `capturemockrc.timesys` in an editor and add

    [command line]
    intercepts = date

This tells CaptureMock to put a fake `date` on the PATH when the test runs, so it can record or replay what the
real one does.

## 4. Record

Run the test in record mode with `python build_and_run.py -rectraffic 1` (in the GUI: on the "Running" tab, set
the CaptureMock option to "Record"). The test reports new results in `externalmocks`. Look at that file and work out
the syntax: `<-CMD:` is the command the program ran, `->OUT:` is what came back. Then approve it.

## 5. Replay

Run the test again in the normal (replay) mode, with plain `python build_and_run.py`. It stays green even though the clock has moved on, because the
program now gets the recorded output instead of running the real `date`.

To check that replay is really happening, edit one of the times in `externalmocks.timesys` and rerun: the test
should now show a difference in stdout. Change it back afterwards.

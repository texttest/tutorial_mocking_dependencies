# Pet Store

`petstore.py` downloads the Swagger description of the public demo service at
https://petstore.swagger.io/v2/swagger.json using the `requests` library, and checks which Swagger version it declares.
It prints the version, says whether it is the expected version (2.0) and exits with 0 for success or non-zero for failure.
It also dumps the whole downloaded document to stderr.

A test that calls the real service is slow, needs network access, and breaks whenever someone changes the service.
In this exercise you will record the HTTP traffic once and replay it afterwards.

## 1. Look at the program

It needs the `requests` library, which is installed in this folder's uv environment, so run it with

    uv run python petstore.py

## 2. Create a test against the real service

Start TextTest from this folder:

    python build_and_run.py

Create a test called "swagger" (a directory `swagger`, listed in `testsuite.petstore`), run it and approve it. Look at how much is in stderr. Consider what
would happen to this test if the service was down, or if someone edited its description.

## 3. Intercept the `requests` module

This time the dependency is a Python module, not a command, so you need a different section in
`capturemockrc.petstore`:

    [python]
    intercepts = requests

Run in record mode with `python build_and_run.py -rectraffic 1`. You get a new `pythonmocks` file. Read the
first few lines: `<-PYT:` lines are calls the program made into `requests`, and `->RET:` lines are what came back.
`Instance(...)` stands for an object that CaptureMock fakes for you. Approve it.

## 4. Replay

Run normally. The test should be green, and it should stay green with the network turned off.

If it reports "missing results for pythonmocks" instead, CaptureMock isn't being loaded into the program, and the real
service is being called. Check that `config.petstore` still has its `interpreter:` line, which runs the program in this
folder's uv environment where CaptureMock is installed. Don't approve that result, because approving it deletes the
recorded `pythonmocks` file.

## 5. Cover the other outcomes

The program has more than one outcome, but the real service only ever gives you the happy path. You can edit the
recorded mocks to create tests for the other outcomes:

* Copy your test directory under a new name (and add the name to `testsuite.petstore`), and in the copy's `pythonmocks` file change `"swagger":"2.0"`
  to another version. Run it, check that the output and exit code are what you expect, and approve.
* Make another test where the service returns something that isn't JSON. In the `pythonmocks` file, change the
  `Content-Type` value from `'application/json'` to `'text/html'`. The program won't read the body in that case, so
  also delete the `<-PYT:response1.text` line and the long `->RET:` that follows it.

Is the program's message for the non-JSON case what you would expect?

## Optional extension: the shell version

`petstore.sh` does the same job with `curl` and `jq` (you need both installed, and it only runs on Linux/macOS).
You can test it with the same tests, by making it a TextTest *version*:

1. Create `config.petstore.sh` containing just

       executable:${TEXTTEST_ROOT}/petstore.sh

   and run with `python build_and_run.py -v sh`. It fails, because it calls the real service and doesn't use
   `requests` at all.
2. Add a `[command line]` section to `capturemockrc.petstore` intercepting `curl`, and run version `sh` in record mode.
   This time you get an `externalmocks` file, like in the current time exercise. Only `curl` is faked: `jq` still
   runs for real, on the recorded output.
3. Approve with "Approve Version sh" (the console numbers its options, so check which number that is). Be careful: "Approve Version sh.rectraffic" saves the files under the wrong
   version name. TextTest also complains about "missing results for pythonmocks", because the shell version makes no
   Python calls. That's expected: approving version `sh` records that the file is absent for this version.
4. Add `extra_version:sh` to `config.petstore`, so that every run tests both programs.

You'll notice curl's progress meter ends up in the recorded stderr. How could you get rid of it?

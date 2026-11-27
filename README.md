# TextTest Tutorial - Mocking Dependencies

## Instructions
Prerequisites - do the TextTest tutorial part 1 before this one.

Do the exercises in the order below. Look at the branch 'with_tests' for sample solutions.

For each exercise, change directory into the subfolder and start texttest there, for example

    cd current_time_system
    texttest -a timesys -d .

An initial texttest config file is provided, so you don't need to create one with "texttest --new". The basic idea is to test the program given as 'executable'. Your tests should cover all the main functionality of the program and pass reliably. Each exercise folder has a README with step-by-step instructions.

## Setup: CaptureMock must be visible to the program under test

These exercises use [CaptureMock](https://www.texttest.org/index.php?page=capturemock), a separate package that TextTest does not install for you. Both TextTest and the program under test need it:

* TextTest needs it to enable the CaptureMock features. Without it, every test comes back "not compared".
* TextTest runs the Python programs here with the `python` it finds on your PATH (`py -3` on Windows). **That Python needs both `capturemock` and `requests` installed.** When CaptureMock replays Python calls, it runs inside the program's own process, so the program's Python has to be able to import it.

If you installed TextTest in its own isolated environment (for example with `pipx` or `uv tool install`), installing capturemock there (e.g. `uv tool install texttest --with capturemock`) only covers the first point: your normal `python` still can't see it. The simplest setup that covers both is a virtual environment for this tutorial:

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install texttest capturemock requests

Check it with:

    python -c "import capturemock, requests; print('ok')"

If you skip this, recording seems to work but replaying silently doesn't: the program talks to the real dependency again, and TextTest reports "missing results for pythonmocks". Don't approve that result, because approving it deletes your recorded mocks.

## Exercises

* Current Time - current_time_system (Linux/macOS only, as it uses the unix `date` command)
* Pet Store - petstore (needs internet access the first time, to record the mocks)
* CI Script - ci_script (Linux/macOS only, needs git and a C compiler; the hardest one)

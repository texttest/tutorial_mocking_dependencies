# TextTest Tutorial - Mocking Dependencies

## Instructions
Prerequisites - do the TextTest tutorial part 1 before this one, and install [uv](https://docs.astral.sh/uv/getting-started/installation/).

Do the exercises in the order below. Look at the branch 'with_tests' for sample solutions.

For each exercise, change directory into the subfolder and run TextTest there with the script provided, for example

    cd current_time_system
    python build_and_run.py

The script uses uv to install everything the exercise needs (TextTest, [CaptureMock](https://www.texttest.org/index.php?page=capturemock) and the program's own dependencies), checks the setup, and starts the TextTest console. When a test fails, the console asks whether to view the differences or approve them. Any arguments you give the script are passed on to TextTest, for example `-rectraffic 1` to record with CaptureMock, or `-t <test name>` to run just one test.

An initial texttest config file is provided, so you don't need to create one with "texttest --new". The basic idea is to test the program given as 'executable'. Your tests should cover all the main functionality of the program and pass reliably. Each exercise folder has a README with step-by-step instructions.

If you'd rather use the TextTest GUI from part 1, start it in the exercise folder with `texttest -a <app> -d .`. Your TextTest installation needs capturemock installed alongside it; the config file already makes the program under test run in the exercise's uv environment.

## Exercises

* Current Time - current_time_system (Linux/macOS only, as it uses the unix `date` command)
* Pet Store - petstore (needs internet access the first time, to record the mocks)
* CI Script - ci_script (Linux/macOS only, needs git and a C compiler; the hardest one)

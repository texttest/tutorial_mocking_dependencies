#!/usr/bin/env python

"""
Creates the two git repositories this exercise needs, next to this script:

  repo    - plays the part of the central repository that developers push to
  source  - a clone of repo, which the CI script updates and builds

Run it once before you start. Running it again deletes both, along with any
logs from running the CI script here, and starts again from scratch.
"""

import os, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))

MAIN_C = """
#include <stdio.h>

int main()
{
  printf("Hello world!\\n");
  return 0;
}
"""


def git(*args, cwd=HERE):
    subprocess.run([ "git", *args ], cwd=cwd, check=True, stdout=subprocess.DEVNULL)


def main():
    for name in [ "repo", "source", "logs" ]:
        path = os.path.join(HERE, name)
        if os.path.exists(path):
            print("Removing", path)
            shutil.rmtree(path)

    repo = os.path.join(HERE, "repo")
    os.makedirs(repo)
    git("init", "--quiet", "--initial-branch=main", cwd=repo)
    # So that you can commit in 'repo' without configuring git first
    git("config", "user.name", "CI Tutorial", cwd=repo)
    git("config", "user.email", "ci-tutorial@localhost", cwd=repo)
    with open(os.path.join(repo, "main.c"), "w") as f:
        f.write(MAIN_C)
    git("add", "main.c", cwd=repo)
    git("commit", "--quiet", "-m", "Hello world", cwd=repo)

    git("clone", "--quiet", "repo", "source")
    print("Created git repositories 'repo' and 'source' in", HERE)


if __name__ == "__main__":
    main()

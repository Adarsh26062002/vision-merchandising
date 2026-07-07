# Must be INCLUDED. vision-central declares its own "build/**" rule, but that rule
# is scoped to vision-central's own subtree and must NOT leak into this sibling
# submodule just because it also happens to have a build/ directory.
def report():
    return "vision-merchandising/build: included (proves no cross-submodule leak)"

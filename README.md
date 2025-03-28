# Spack meta-pkgs repo

This repository groups Spack packages that user may find useful outside of spack.

- Utilities
- Build tools

Conceptually, this repo is similar to `dnf group install`

## Usage

This spack environment will offer an Lmod module `build-tools/master-<hash>`.
Loading this single `build-tools` module will load tools including `bazel`, `cmake`, `git`, `ninja` and `scons` just to name a few.

```yaml
spack:
  specs:
    - build-tools
```

## Packages

- build-tools
- core-packages

.. SPDX-License-Identifier: GPL-3.0-or-later

What are cqfd and cqfd6?
========================

cqfd provides a quick and convenient way to run commands in the current
directory, but within a Docker container defined in a per-project config file.

This becomes useful when building an application designed for another Linux
system, e.g. building an old embedded firmware that only works in an older
Linux distribution.

cqfd uses containers and introduces the concept of build containers to define a
container specifically configured with all the software required to build the
project. Simply install the necessary packages in the container file, and cqfd
makes you feel at home by adding your user and mounting your project workspace
into the build container. In short, cqfd makes it easy to build the image and
execute commands in a fresh container, with only a few lightweight, per-project
static configuration files. As the cherry on top, cqfd can also build the
project for different architectures thanks to multi-platform images and
emulation.

cqfd6 is a fork of cqfd fixing several broken things in the upstream project
(hazardous .ini parser, no cleaning commands, inconsistent pulling behaviour,
image naming, ambiguous ``run`` command and ``custom_img_name`` property...). It
deprecates the former CLI in favor of a much simpler and more common one,
similar to the CLI of ``sudo``.

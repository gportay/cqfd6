.. SPDX-License-Identifier: GPL-3.0-or-later

Multi-platform
==============

Docker supports `multi-platform`_ images; such images can run on multiple
platforms (``amd64``, ``arm64``, etc.). Therefore, ``cqfd`` takes advantage
of this to build and run containers for different architectures thanks to QEMU
and binfmt on Linux.

Example:

Specify the desired platform in the ``Dockerfile``, as shown below:

::

	FROM --platform=linux/arm64 ubuntu:24.04
	(...)

Test the build container:

::

	$ cqfd uname -m
	aarch64

Additionally, ``cqfd`` supports the option ``--platform TARGET``, the
environment variable ``CQFD_PLATFORM``, and the build property ``platform=``
to set the desired platform dynamically.

Examples:

::

	$ cqfd --platform linux/arm64 uname -m
	aarch64

::

	$ export CQFD_PLATFORM="linux/arm64"
	$ cqfd uname -m
	aarch64

::

	$ cat Cqfdfile
	[project]
	org='fooinc'
	name='multi-platform'

	[arm64]
	platform='linux/arm64'

	[build]
	command='uname -a'
	$ cqfd uname -m
	x86_64
	$ cqfd --build arm64 uname -m
	aarch64

.. SPDX-License-Identifier: GPL-3.0-or-later

Using cqfd on a daily basis
===========================

Regular builds
--------------

To build your project from the configured build environment with the default
build command as configured in ``Cqfdfile``, use:

::

	$ cqfd

Alternatively, you may want to specify a single custom command to be executed
from inside the build container.

::

	$ cqfd make clean

Or custom commands composed with shell grammar:

::

	$ cqfd sh -c "make linux-dirclean && make foobar-dirclean"

Or run a shell script with arguments:

::

	$ cqfd sh ./build.sh debug

When ``cqfd`` is running, the current directory is mounted by Docker as a
volume. As a result, all the build artefacts generated inside the build
container are still accessible in this directory after the build container has
been stopped and removed.

Release
-------

The ``--release`` option creates a release tarball for your project. The
release files (as specified in your ``Cqfdfile``) will be included inside
the release archive.

::

	$ cqfd --release

The resulting release file is then named according to the archive template,
which defaults to ``%Po-%Pn.tar.xz``.

Flavors
-------

Flavors are used to create alternate build scenarios, for example, to use
another build container or another build command (see
:ref:`Using build flavors <build-flavors>`).

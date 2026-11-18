.. SPDX-License-Identifier: GPL-3.0-or-later

Using cqfd in an advanced way
=============================

Running a shell in the build container
--------------------------------------

You can open an interactive shell in your build container.

Example:

::

	fred@host:~/project$ cqfd bash
	fred@container:~/project$

Use cqfd as an interpreter for shell scripts
--------------------------------------------

You can write a shell script and run it in your build container.

Example:

::

	fred@host:~/project$ cat get-container-pretty-name.sh
	#!/usr/bin/env -S cqfd sh
	if ! test -e /.dockerenv; then
	    exit 1
	fi
	source /etc/os-release
	echo "$PRETTY_NAME"
	fred@host:~/project$ ./get-container-pretty-name.sh
	Debian GNU/Linux 13 (trixie)

Use cqfd as a standard shell for binaries
-----------------------------------------

You can even use ``cqfd`` as a standard ``$SHELL`` so binaries honoring that
variable run shell commands in your build container.

Example:

::

	fred@host:~/project$ make SHELL="cqfd sh"
	Available make targets:
	   help:             This help message
	   man:              Generate manual pages
	   install:          Install script, manual pages, doc and resources
	   uninstall:        Remove script, manual pages, doc and resources
	   test:             Run functional tests
	   check:            Run analysis tool
	   clean:            Clean temporary files
	   maintainer-clean: Delete almost everything
	   sources:          Make sources needed for packaging

Manual page
-----------

For a more thorough description of the ``cqfd`` commands, options, and
environment variables, please refer to `cqfd(1)`_.

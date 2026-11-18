.. SPDX-License-Identifier: GPL-3.0-or-later

Key files and directories
=========================

A cqfd project uses two key files and directories.

The ``Cqfdfile`` file defines the cqfd project information and the build
command. It is controlled by the ``-f`` option or the ``CQFDFILE`` environment
variable. Also, it serves to locate the root of the cqfd project. The root
directory is the parent of the ``Cqfdfile`` file, and it is referred to as the
*project* or *working* directory. This directory is bind-mounted into the build
container and is controlled by the ``-w`` option or the ``CQFD_WORKDIR``
environment variable.

The ``Dockerfile`` is located according to the ``dockerfile`` build property,
relative to the project directory; it defaults to ``docker/Dockerfile``.

All these files and directories are interpreted relative to the current working
directory if specified with a relative path. Additionally, the ``--directory``
option changes the working directory, meaning that these files and directories
are then relative to the new working directory.

In some cases, you may want to use alternate cqfd filenames and/or an external
directory. The following options allow you to control cqfd configuration files:

To change the current working directory, use the ``--directory`` option:

::

	$ cqfd --directory external/directory

To specify an alternate Cqfdfile, use the ``--cqfdfile`` option:

::

	$ cqfd --cqfdfile Cqfdfile_alt

To specify an alternate working directory, use the ``--working-directory``
option:

::

	$ cqfd --working-directory ..

These options can be combined, for example to use out-of-tree cqfd files if
these files cannot be committed to the project.

Example:

::

	~/src$ tree out-of-tree-cqfd-files/
	out-of-tree-cqfd-files/
	├── Cqfdfile
	└── docker
	    └── Dockerfile

	2 directories, 2 files
	~/src$ cd buildroot
	~/src/buildroot$ cqfd --working-directory . --cqfdfile ../out-of-tree-cqfd-files/Cqfdfile
	# or sourcing environment from a file
	~/src/buildroot$ cat environment
	export CQFD_WORKDIR=.
	export CQFDFILE=../out-of-tree-cqfd-files/Cqfdfile
	~/src/buildroot$ source environment
	~/src/buildroot$ cqfd
	(...)

.. SPDX-License-Identifier: GPL-3.0-or-later

Cqfdfile
========

The file ``Cqfdfile`` at the root of your project contains the information
required to support project tooling. It is written in an .ini-like format and
`samples/Cqfdfile <samples-Cqfdfile_>`_ is an example.

Here is a sample ``Cqfdfile`` file:

::

	[project]
	org='fooinc'
	name='buildroot'

	[build]
	command='make foobar_defconfig && make && asciidoc README.FOOINC'
	files='README.FOOINC output/images/sdcard.img'
	archive='cqfd-%Gh.tar.xz'

Comments
--------

The ``Cqfdfile`` file supports Unix shell and .ini comments: words after the
character ``#`` or ``;`` are ignored to the end of the line.

Include files
-------------

The ``include`` directive causes *cqfd* to parse a given file, and to include
that file's contents at the location of the include statement.

.. _build-flavors:

Using build flavors
-------------------

In some cases, it may be desirable to build the project using variations of the
build and release methods (for example, a debug build). This is made possible in
``cqfd`` with the build flavors feature.

In the ``Cqfdfile`` file, one or more flavors may be listed in the ``[build]``
section, each referencing the section of the same name.

::

	[fedora]
	command='make FEDORA=1'
	dockerfile='docker/fedora/Dockerfile'

	[debug]
	command='make DEBUG=1'
	files='myprogram Symbols.map'

	[build]
	command='make'
	files='myprogram'

A flavor will typically redefine some keys of the build section: ``command``,
``files``, ``archive``, ``dockerfile``.

Manual page
-----------

For a more thorough description of the ``Cqfdfile`` configuration file, please
refer to `Cqfdfile(5)`_.

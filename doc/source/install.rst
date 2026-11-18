.. SPDX-License-Identifier: GPL-3.0-or-later

Installing/removing cqfd6
=========================

From source
-----------

First, clone this repository:

::

	$ git clone https://github.com/gportay/cqfd6.git

Then, install the script and its resources:

::

	$ make install

Finally, uninstall the script and its resources:

::

	$ make uninstall

The Makefile honors both *PREFIX* (``/usr/local``) and *DESTDIR* (empty)
variables:

::

	$ make install PREFIX=/opt
	$ make install PREFIX=/usr DESTDIR=package

.. _building-and-installing-package:

Building and installing package
-------------------------------

Arch Linux or Manjaro
~~~~~~~~~~~~~~~~~~~~~

If you use an Arch Linux derivative distribution based on the pacman package
manager, you can build the latest released version of the ``cqfd6`` package
via:

::

	$ makepkg

Or, the current unreleased version of the ``cqfd6-git`` package via:

::

	$ makepkg -f PKGBUILD-git

*Note*: The artefacts are available in the current directory.

Debian or Ubuntu
~~~~~~~~~~~~~~~~

If you use a Debian derivative distribution based on the dpkg package manager,
you can build the latest released version of the ``cqfd6`` package via:

::

	$ dpkg-buildpackage -us -uc

*Note*: The artefacts are available in the parent directory.

Red Hat Linux or Fedora
~~~~~~~~~~~~~~~~~~~~~~~

If you use an RPM-based distribution, you can build the latest released version
of the ``cqfd6`` package via:

::

	$ rpmdev-setuptree
	$ cp cqfd6.spec ~/rpmbuild/SPECS/
	$ cd ~/rpmbuild/SPECS
	$ rpmbuild --undefine=_disable_source_fetch --define='_dockerlibdir %{_exec_prefix}/lib/docker' -ba cqfd6.spec
	$ cp ~/rpmbuild/SRPMS/*.src.rpm ~/rpmbuild/RPMS/*/*.rpm "$OLDPWD"

*Note*: The artefacts are available in ``~/rpmbuild/RPMS`` and
``~/rpmbuild/SRPMS`` directories.

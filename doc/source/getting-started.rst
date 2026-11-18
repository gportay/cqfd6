.. SPDX-License-Identifier: GPL-3.0-or-later

Getting started
===============

Just follow these steps:

* :doc:`Install requirements <requirements>`
* :doc:`Install cqfd from source <install>`
  or :ref:`Build and install package <building-and-installing-package>`
* Go into your project's directory
* Create a `Cqfdfile <Cqfdfile(5)_>`_ file
* Create a `Dockerfile`_ and save it as ``docker/Dockerfile``

The project uses itself to build the documentation and release packages. The
in-tree files `Cqfdfile`_, the `docker <docker-directory_>`_ directory, and
the three cqfd shell scripts — `make-deb.sh`_, `make-pkg.sh`_, and
`make-rpm.sh`_ — provide good examples of how to set up a project and add
custom scripting. Additional examples can be found in the `samples`_
directory.

``cqfd`` will use the provided ``Dockerfile`` to create a normalized runtime
build environment for your project.

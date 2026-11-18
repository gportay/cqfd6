.. SPDX-License-Identifier: GPL-3.0-or-later

Remove images
=============

Running ``cqfd`` creates and names a new Docker image each time the
``Dockerfile`` is modified, which may lead to a large number of unused images
that are not automatically purged.

To remove the image associated with the current version of the ``Dockerfile``,
use:

::

	$ cqfd --deinit

If a flavor redefines the dockerfile key of the build section, use:

::

	$ cqfd --build fedora --deinit

To list all created images, use:

::

	$ cqfd --ls

To collect all unused images across all user projects on the system, use:

::

	$ cqfd --gc

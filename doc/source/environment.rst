.. SPDX-License-Identifier: GPL-3.0-or-later

Build container environment
===========================

When ``cqfd`` runs, a build container is launched as the environment in which
to run the ``command``. Within this environment, commands are run as the same
user as the one invoking ``cqfd`` (with a fallback to the 'builder' user in
case it cannot be determined). So that this user has access to local files, the
current working directory is mapped to the same location inside the build
container.

SSH handling
------------

The local ``~/.ssh`` directory is also mapped to the corresponding directory in
the build container. This effectively enables SSH agent forwarding so a build
can, for example, pull authenticated git repositories.

Terminal job control
--------------------

When ``cqfd`` runs a command as the unprivileged user that called it in the
first place, *su(1)* is used to run the command. This brings a limitation for
processes that require a controlling terminal (such as an interactive shell),
as ``su`` will prevent the command executed from having one with very old
versions of ``su`` (`see <0b69ccba9000b9298c8f0b39416884c697b50a38_>`_).

::

	$ cqfd bash
	bash: cannot set terminal process group (-1): Inappropriate ioctl for device
	bash: no job control in this shell

To work around this limitation, ``cqfd`` will use *sudo(8)* when it is
available in the build container instead. The user is responsible for including
it in the related ``Dockerfile``.

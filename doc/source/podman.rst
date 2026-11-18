.. SPDX-License-Identifier: GPL-3.0-or-later

Using podman
============

`podman`_ may be used instead of `docker`_, but with limited functionality,
for example when dealing with extra groups.

To use ``podman`` instead of ``docker``, set the following in your
environment, e.g. in your ``.profile``, ``.bashrc`` or ``.zshrc``:

::

	export CQFD_DOCKER="podman"
	export PODMAN_USERNS="keep-id"

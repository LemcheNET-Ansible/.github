<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/LemcheNET-Ansible/.github/main/branding-kit/logos/svg/logo-horizontal-dark.svg">
    <img src="https://raw.githubusercontent.com/LemcheNET-Ansible/.github/main/branding-kit/logos/svg/logo-horizontal-light.svg" alt="Lemche.NET Ansible" height="84">
  </picture>
</p>

# Ansible content from Lemche.NET

Ansible collections by [Valdemar Lemche](https://lemche.net): roles, modules and filters for Linux servers and the services on them. They come from running a real network at home, and are rewritten so that others can use them.

**Status: early.** `lemchenet.edgeos`, `lemchenet.system` and `lemchenet.identity` are published. They are installed from GitHub, because they are not on Ansible Galaxy yet. The others become public one at a time, when each role has a test that checks its result.

## What you can use now

| Project | What it does |
| :-- | :-- |
| [lemchenet.edgeos](https://github.com/LemcheNET-Ansible/lemchenet.edgeos) | Modules and plugins to manage Ubiquiti EdgeOS routers. [Documentation](https://ansible.lemche.net/collections/lemchenet/edgeos/) |
| [lemchenet.system](https://github.com/LemcheNET-Ansible/lemchenet.system) | Roles for basic Linux configuration: packages, users, time, logs, mail and firewall. [Documentation](https://ansible.lemche.net/collections/lemchenet/system/) |
| [lemchenet.identity](https://github.com/LemcheNET-Ansible/lemchenet.identity) | Roles for an LDAP server with replication and backup, and for a root certificate authority. Filters to read and write LDIF. [Documentation](https://ansible.lemche.net/collections/lemchenet/identity/) |
| [ansible-filters-ldif](https://github.com/LemcheNET-Ansible/ansible-filters-ldif) | The older version of the LDIF filters. `lemchenet.identity` replaces it |

## What to expect from a collection

- **It asks, it does not fetch.** Secrets are variables that you set. No role reads them from a server of ours.
- **It is documented.** Every variable is described, in the same format as the collections on docs.ansible.com.
- **It says what was tested.** Every README has a Status section that also names what was not tested.
- **It is versioned.** [Semantic versioning](https://semver.org/) and a changelog. A renamed role or variable is never a surprise in a minor version after 1.0.0.

## More

- Website: [ansible.lemche.net](https://ansible.lemche.net), with why, what and how, and the documentation of published collections
- Contributing: [CONTRIBUTING.md](https://github.com/LemcheNET-Ansible/.github/blob/main/CONTRIBUTING.md)
- Security: report privately, as described in [SECURITY.md](https://github.com/LemcheNET-Ansible/.github/blob/main/SECURITY.md)
- Other projects: [LemcheNET](https://github.com/LemcheNET)

Collections are licensed under GPL-3.0-or-later. Not affiliated with Red Hat or the Ansible project.

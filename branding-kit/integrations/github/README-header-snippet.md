# Header for a README

Paste this at the very top of a `README.md`. It links to the logo and does not copy it, so a change to the logo shows everywhere. The addresses are absolute, so they also work outside GitHub.

```html
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/LemcheNET-Ansible/.github/main/branding-kit/logos/svg/logo-horizontal-dark.svg">
    <img src="https://raw.githubusercontent.com/LemcheNET-Ansible/.github/main/branding-kit/logos/svg/logo-horizontal-light.svg" alt="Lemche.NET Ansible" height="84">
  </picture>
</p>
```

reStructuredText cannot switch between light and dark. Use the icon, which is readable on both:

```rst
.. image:: https://raw.githubusercontent.com/LemcheNET-Ansible/.github/main/branding-kit/logos/svg/icon-terminal-chevron.svg
   :alt: Lemche.NET Ansible
   :width: 96
```

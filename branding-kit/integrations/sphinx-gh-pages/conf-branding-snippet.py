# Lemche.NET Ansible: the branding settings in docs/conf.py of ansible.lemche.net.
# Copy favicons/favicon.svg and integrations/sphinx-gh-pages/lemchenet-ansible.css to docs/_static/.

html_static_path = ["_static"]
html_css_files = ["lemchenet-ansible.css"]
# Not html_logo and html_favicon: sphinx_ansible_theme gets their paths wrong on pages in subfolders.
html_context = {"logo": "favicon.svg", "favicon": "favicon.svg"}

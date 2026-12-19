{
    'name': 'Google Reviews Widget',
    'version': '20.0.1.0.1',
    'summary': 'Show your reviews from Google, Facebook, Trustpilot, Yelp, Tripadvisor and 30+ other platforms on your Odoo website. Needs a free BlooTrue account',
    'description': """
Google Reviews Widget
=====================
A website block that shows your reviews from Google, Facebook, Trustpilot,
Yelp, Tripadvisor and 30+ other platforms. Connect your BlooTrue account, drop
the BlooTrue Reviews block on any page and pick one of your widgets.

An outside service
------------------
The block shows widgets from BlooTrue, an outside service run by BlooLab
Technologies Inc. It needs a free BlooTrue account. The free plan shows 1
widget with the latest 10 reviews. Paid plans are billed by BlooTrue, not
through Odoo.

What is sent to BlooTrue, and when
----------------------------------
* When an administrator clicks Connect BlooTrue in Settings: this site's
  address, the platform (Odoo) and this module's version. Odoo sends nothing
  before that click.
* While connected: a request for the list of your widgets, when Settings or
  the block's panel is opened.
* When you disconnect or uninstall: that the connection has ended, or that the
  module was uninstalled.
* When someone visits a page with the block: their browser loads the widget
  from api.blootrue.com.

Nothing else from Odoo is sent: no customers, orders or users.
Privacy policy: www.blootrue.com/legal/privacy
""",
    'category': 'Website/Website',
    'author': 'BlooLab Technologies Inc.',
    'maintainer': 'BlooLab Technologies Inc.',
    'website': 'https://www.blootrue.com',
    'support': 'info@blootrue.com',
    'license': 'LGPL-3',
    'depends': ['website'],
    'data': [
        'views/res_config_settings_views.xml',
        'views/connect_templates.xml',
        'views/snippets/s_blootrue.xml',
        'views/snippets/snippets.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'blootrue/static/src/interactions/embed.js',
            'blootrue/static/src/interactions/blootrue_widget.js',
            'blootrue/static/src/scss/blootrue.scss',
        ],
        'website.website_builder_assets': [
            'blootrue/static/src/interactions/embed.js',
            'blootrue/static/src/website_builder/**/*',
        ],
        'website.assets_inside_builder_iframe': [
            'blootrue/static/src/interactions/blootrue_widget.edit.js',
        ],
    },
    'images': ['static/description/banner.png'],
    'uninstall_hook': 'uninstall_hook',
    'installable': True,
    'application': False,
}

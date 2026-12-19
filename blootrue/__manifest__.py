# BlooTrue Reviews for Odoo. build.sh writes the 19.0 package from this one
# (version prefix and the website builder files); see README.md.
{
    'name': 'Live Reviews Widget: Google, Trustpilot & 30+ Platforms',
    'version': '19.0.1.0.0',
    'summary': 'Show your real Google, Facebook, Trustpilot and Yelp reviews on your Odoo website, always up to date',
    'description': """
BlooTrue Reviews
================
Connect your BlooTrue account, drop the BlooTrue Reviews block on any page
and pick one of your widgets. New reviews show up on their own.
""",
    'category': 'Website/Website',
    'author': 'BlooLab Technologies Inc.',
    'maintainer': 'BlooLab Technologies Inc.',
    'website': 'https://www.blootrue.com/blog/how-to-add-reviews-to-odoo',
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

# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.
{
    'name': "Website User Force Login",
    'version': '18.0.0.0',
    'category': 'Website',
    'summary': "Website user force login button website force user sign in popup force webshop login force login on website user force sign in on web store website force user login button force website user login popup website force login button force website login",
    'description': """

        Force User Website Login Odoo App helps users to make compulsory login or sign-in when they check something on website. User can enable 'Is User Force Login' checkbox from website configuration to force users to login in website to explore more. When non login user can check something on website, Login popup will come and ask for login to explore more in website.

    """,
    'author': 'BROWSEINFO',
    "price": 19,
    "currency": 'EUR',
    'website': 'https://www.browseinfo.com/demo-request?app=bi_force_user_login&version=18&edition=Community',
    'depends': ['base', 'website'],
    'data': [
        'views/views.xml',
        'views/templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'bi_force_user_login/static/src/js/custom.js',
        ],
    },
    'license':'OPL-1',
    'installable': True,
    'auto_install': False,
    'live_test_url':'https://www.browseinfo.com/demo-request?app=bi_force_user_login&version=18&edition=Community',
    "images":['static/description/Force-User-Login-Banner.gif'],
}
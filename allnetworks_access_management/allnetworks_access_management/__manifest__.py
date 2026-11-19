# -*- coding: utf-8 -*-
#################################################################################
# Author      : Terabits Technolab (<www.terabits.xyz>)
# Copyright(c): 2023-25
# All Rights Reserved.
#
# This module is copyright property of the author mentioned above.
# You can't redistribute/reshare/recreate it for any purpose.
#
#################################################################################

{
    'name': 'ALLNETWORKS Access Management',
    'version': '19.0.2.0.2',
    'sequence': 5,
    'author': 'ALLNETWORKS',
    'license': 'OPL-1',
    'category': 'Services',
    'website': 'https://www.allnetworks.com',
    'summary': """""",

    'description': """""",
    "images": ["static/description/banner.gif"],
    "price": "342.97",
    "currency": "USD",
    'data': [
        'security/res_groups.xml',
        'security/ir.model.access.csv',
        'data/view_data.xml',
        'views/access_management_view.xml',
        'views/res_users_view.xml',
        'views/store_model_nodes_view.xml',
    ],
    'assets': {
    'web.assets_backend': [
        'allnetworks_access_management/static/src/js/action_menus.js',
        'allnetworks_access_management/static/src/js/hide_chatter.js',
        'allnetworks_access_management/static/src/js/cog_menu.js',
        'allnetworks_access_management/static/src/js/list_spreadsheet.js',
        'allnetworks_access_management/static/src/js/form_controller.js',
        'allnetworks_access_management/static/src/xml/mailChatter.xml',
        'allnetworks_access_management/static/src/js/model_field_selector.js',
        'allnetworks_access_management/static/src/js/search_bar_menu.js',
        'allnetworks_access_management/static/src/js/custom_group_by_item.js',
        'allnetworks_access_management/static/src/xml/custom_group_by_item.xml',
    ],
},

    'depends': ['base','mail','web','allnetworks_web_domain_widget'],
    'post_init_hook': 'post_install_action_dup_hook',
    'application': True,
    'installable': True,
    'auto_install': False,
}

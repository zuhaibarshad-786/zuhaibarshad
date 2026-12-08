# -*- coding: utf-8 -*-
#################################################################################
# Author      : Terabits Technolab (<www.terabits.xyz>)
# Copyright(c): 2023-25
# All Rights Reserved.
#
# This module is copyright property of the author mentioned above.
# You can`t redistribute it and/or modify it.
#
#################################################################################
{
    "name": "ALLNETWORKS Web Domain Widget",
    "version": "19.0.2.0.1",
    "summary": "Set all relational fields domain by selecting its records unsing `in, not in` operator.",
    "sequence": 10,
    "author": "ALLNETWORKS",
    "license": "OPL-1",
    "website": "https://www.allnetworks.com",
    "description": """
      
        """,
    "price": "5.00",
    "currency": "USD",
    "depends": ["web"],
    "assets": {
        "web.assets_backend": [
            "allnetworks_web_domain_widget/static/src/tree_editor/*.js",
            "allnetworks_web_domain_widget/static/src/tree_editor/*.xml",
            "allnetworks_web_domain_widget/static/src/domain_selector/*.js",
            "allnetworks_web_domain_widget/static/src/domain_selector/*.xml",
            "allnetworks_web_domain_widget/static/src/domain_selector_dialog/*.js",
            "allnetworks_web_domain_widget/static/src/domain_selector_dialog/*.xml",
            "allnetworks_web_domain_widget/static/src/domain/*.js",
            "allnetworks_web_domain_widget/static/src/domain/*.xml",
            "allnetworks_web_domain_widget/static/src/model_field_selector/*.js", 
            "allnetworks_web_domain_widget/static/src/model_field_selector/*.xml", 
            "allnetworks_web_domain_widget/static/src/autocomplete/*",
            "allnetworks_web_domain_widget/static/src/record_selectors/*.js",
            "allnetworks_web_domain_widget/static/src/record_selectors/*.xml",
            "allnetworks_web_domain_widget/static/src/name_service.js"
        ],
    },
    "images": ["static/description/banner.png"],
    "application": True,
    "installable": True,
    "auto_install": False,
}

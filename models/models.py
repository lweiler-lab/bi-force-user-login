# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Website(models.Model):

    _inherit = "website"
    _description = "Website"

    is_user_force_login = fields.Boolean(String="Force User Login")
    homepage_path = fields.Char(String="Homepage", default="/")

class ResConfigSettings(models.TransientModel):
     _inherit = 'res.config.settings'


     is_user_force_login = fields.Boolean(String="Force User Login", related="website_id.is_user_force_login", readonly=False)

class Base(models.AbstractModel):
    _inherit = 'base'

    def _valid_field_parameter(self, field, name):
        return name == 'String' or super()._valid_field_parameter(field, name)
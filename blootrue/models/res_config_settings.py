import secrets
import time
from urllib.parse import urlencode

from odoo import api, fields, models
from odoo.exceptions import AccessError
from odoo.http import request

from .blootrue_connect import APP, PLATFORM

STATE_SECONDS = 1800
RETURN_PATH = '/blootrue/connect/return'


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    blootrue_connected = fields.Boolean(compute='_compute_blootrue')
    blootrue_account = fields.Char(compute='_compute_blootrue')
    blootrue_plan = fields.Char(compute='_compute_blootrue')
    blootrue_widget_count = fields.Integer(compute='_compute_blootrue')

    @api.depends_context('uid')
    def _compute_blootrue(self):
        connect = self.env['blootrue.connect']
        conn = connect._connection()
        count = len(connect._widgets()) if conn else 0
        for rec in self:
            rec.blootrue_connected = bool(conn)
            rec.blootrue_account = conn['name'] if conn else False
            rec.blootrue_plan = (conn['plan'] or '').capitalize() if conn else False
            rec.blootrue_widget_count = count

    def _blootrue_check_admin(self):
        if not self.env.user.has_group('base.group_system'):
            raise AccessError(self.env._("Only administrators can connect BlooTrue."))

    def action_blootrue_connect(self):
        """Off to BlooTrue with a one-time state, coming back to this same site."""
        self._blootrue_check_admin()
        site = request.httprequest.url_root.rstrip('/')
        state = secrets.token_urlsafe(24)
        request.session['blootrue_state'] = {'v': state, 'exp': int(time.time()) + STATE_SECONDS}
        return {
            'type': 'ir.actions.act_url',
            'target': 'self',
            'url': APP + '/connect/' + PLATFORM + '?' + urlencode({
                'site': site,
                'return': site + RETURN_PATH,
                'state': state,
                'utm_source': 'odoo',
                'utm_medium': 'module',
                'utm_campaign': 'connect',
            }),
        }

    def action_blootrue_disconnect(self):
        """Widgets already on pages keep showing; only this Odoo forgets the account."""
        self._blootrue_check_admin()
        self.env['blootrue.connect']._forget()
        return {'type': 'ir.actions.client', 'tag': 'reload'}

    def action_blootrue_refresh(self):
        self._blootrue_check_admin()
        self.env['blootrue.connect']._widgets(refresh=True)
        return {'type': 'ir.actions.client', 'tag': 'reload'}

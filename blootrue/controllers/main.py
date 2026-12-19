import hmac
import time

from odoo import http
from odoo.http import request

SETTINGS = '/odoo/action-website.action_website_configuration'


class BlooTrueConnectController(http.Controller):

    @http.route('/blootrue/connect/return', type='http', auth='user', methods=['GET'], sitemap=False)
    def connect_return(self, state='', code='', error='', **kw):
        """Back from BlooTrue with ?code&state (or ?error=access_denied). The state is spent first, whatever happens next."""
        saved = request.session.pop('blootrue_state', None)
        env = request.env
        if not env.user.has_group('base.group_system'):
            return self._result(env._("Only administrators can connect BlooTrue."))
        if (not isinstance(saved, dict) or not isinstance(saved.get('v'), str) or not saved['v']
                or int(saved.get('exp') or 0) < time.time() or not hmac.compare_digest(saved['v'], str(state))):
            return self._result(env._("This connect link has expired. Go back to Settings and click Connect again."))
        if error:
            return self._result(env._("Connecting was cancelled. Nothing was changed."), ok=True)
        site = request.httprequest.url_root.rstrip('/')
        done, message = env['blootrue.connect']._exchange(str(code), site)
        if done:
            return request.redirect(SETTINGS)
        return self._result(message or env._("We could not finish connecting. Go back to Settings and try again."))

    def _result(self, message, ok=False):
        return request.render('blootrue.connect_result', {'message': message, 'ok': ok, 'settings': SETTINGS})

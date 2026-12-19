"""Calls to BlooTrue's site connections, the same flow the WordPress plugin
and the other CMS modules use.

Connect: Settings > Website > BlooTrue Reviews > Connect sends the admin to
app.blootrue.com/connect/odoo with a one-time state (kept in the Odoo
session). BlooTrue sends the browser back to /blootrue/connect/return on
this same site with a single-use code, which the server trades at
POST /api/site-connections/token for a token that can only list the
account's widgets and name the account. The token lives in a system
parameter (blootrue.connection), which only administrators can read.

The website builder reads the widget list through list_widgets(); the page
only ever stores a widget's mount class, which embed.js checks again before
anything reaches the page.
"""
import json
import logging
import re
import time

import requests

from odoo import api, models
from odoo.exceptions import AccessError

_logger = logging.getLogger(__name__)

VERSION = '1.0.0'
PLATFORM = 'odoo'
APP = 'https://app.blootrue.com'
API = 'https://api.blootrue.com'
ID_RE = re.compile(r'^[A-Za-z0-9_-]{6,40}$')
TYPES = ('reviews', 'showcase', 'photo-quote', 'video-reviews')
PARAM_CONNECTION = 'blootrue.connection'
PARAM_WIDGETS = 'blootrue.widgets'
# A test stub's address, set by hand in System Parameters; empty in production.
PARAM_API = 'blootrue.api'
CACHE_SECONDS = 300


def widgets_from(body):
    """The widgets in an API answer, only the ones with a real id."""
    out = []
    items = body.get('widgets') if isinstance(body, dict) else None
    for w in items if isinstance(items, list) else []:
        if not isinstance(w, dict) or not isinstance(w.get('id'), str) or not ID_RE.match(w['id']):
            continue
        out.append({
            'id': w['id'],
            'type': w.get('type') if w.get('type') in TYPES else 'reviews',
            'name': str(w.get('name') or 'Widget')[:120],
            'source': w.get('source') if isinstance(w.get('source'), str) else '',
        })
    return out


def key_of(w):
    """A widget's saved form: its mount class, which embed.js reads."""
    return 'blootrue-' + ('widget' if w['type'] == 'reviews' else w['type']) + '-' + w['id']


class BlooTrueConnect(models.AbstractModel):
    _name = 'blootrue.connect'
    _description = 'BlooTrue connection'

    # -- storage (system parameters, read and written with sudo; the token never leaves the server)

    @api.model
    def _get(self, key):
        params = self.env['ir.config_parameter'].sudo()
        # 20.0 has typed getters (get_str); 19.0 has get_param.
        getter = getattr(params, 'get_str', None) or params.get_param
        return getter(key) or ''

    @api.model
    def _set(self, key, value):
        params = self.env['ir.config_parameter'].sudo()
        if not value:
            params.search([('key', '=', key)]).unlink()
            return
        setter = getattr(params, 'set_str', None) or params.set_param
        setter(key, value)

    @api.model
    def _api(self):
        return (self._get(PARAM_API) or API).rstrip('/')

    @api.model
    def _connection(self):
        """{'token', 'name', 'plan', 'connected'} or None."""
        try:
            conn = json.loads(self._get(PARAM_CONNECTION) or 'null')
        except ValueError:
            return None
        if isinstance(conn, dict) and isinstance(conn.get('token'), str) and conn['token']:
            return conn
        return None

    @api.model
    def _store(self, conn, widgets=None):
        self._set(PARAM_CONNECTION, json.dumps(conn) if conn else '')
        self._set(PARAM_WIDGETS, json.dumps(widgets) if widgets else '')

    # -- the API

    @api.model
    def _call(self, method, path, payload=None, token=None):
        """One call to /api/site-connections. Never raises: (status, body); status 0 = no answer."""
        headers = {'Accept': 'application/json', 'User-Agent': 'BlooTrue-Odoo/' + VERSION}
        if token:
            headers['Authorization'] = 'Bearer ' + token
        try:
            res = requests.request(
                method, self._api() + '/api/site-connections' + path,
                json=payload, headers=headers, timeout=(3, 10),
            )
        except requests.RequestException as e:
            _logger.warning('BlooTrue %s %s failed: %s', method, path, e)
            return 0, {}
        try:
            body = res.json()
        except ValueError:
            body = {}
        return res.status_code, body if isinstance(body, dict) else {}

    @api.model
    def _exchange(self, code, site):
        """Trade the single-use code. Returns (True, None) or (False, the API's own message or None)."""
        status, body = self._call('POST', '/token', {'code': code, 'site': site, 'platform': PLATFORM})
        token = body.get('token')
        if status == 200 and isinstance(token, str) and token:
            account = body.get('account') if isinstance(body.get('account'), dict) else {}
            self._store({
                'token': token,
                'name': str(account.get('name') or '')[:200],
                'plan': str(account.get('plan') or '')[:60],
                'connected': int(time.time()),
            })
            self._report('activated')
            return True, None
        message = body.get('message')
        return False, message[:300] if isinstance(message, str) and message else None

    @api.model
    def _report(self, event):
        conn = self._connection()
        if conn:
            self._call('POST', '/me/events', {'event': event, 'version': VERSION}, conn['token'])

    @api.model
    def _forget(self, event=None):
        """Disconnect (or uninstall): tell BlooTrue, best effort, then forget the token."""
        conn = self._connection()
        if conn:
            if event:
                self._report(event)
            self._call('DELETE', '/me', None, conn['token'])
        self._store(None)

    @api.model
    def _widgets(self, refresh=False):
        """The account's widgets, cached five minutes. A revoked token forgets the connection."""
        conn = self._connection()
        if not conn:
            return []
        try:
            cache = json.loads(self._get(PARAM_WIDGETS) or 'null')
        except ValueError:
            cache = None
        if (not refresh and isinstance(cache, dict) and isinstance(cache.get('list'), list)
                and int(cache.get('at') or 0) > time.time() - CACHE_SECONDS):
            return cache['list']
        status, body = self._call('GET', '/widgets', None, conn['token'])
        if status == 401:
            self._store(None)
            return []
        found = widgets_from(body)
        if status == 200:
            self._store(conn, {'at': int(time.time()), 'list': found})
            return found
        return cache['list'] if isinstance(cache, dict) and isinstance(cache.get('list'), list) else []

    # -- RPC for the website builder

    @api.model
    def list_widgets(self):
        """What the BlooTrue Reviews block's panel lists. Website editors only; never the token."""
        if not self.env.user.has_group('website.group_website_restricted_editor'):
            raise AccessError(self.env._("Only website editors can list BlooTrue widgets."))
        conn = self._connection()
        return {
            'connected': bool(conn),
            'account': conn['name'] if conn else '',
            'widgets': [
                {
                    'key': key_of(w),
                    'label': w['name'] + ' (' + ((w['source'] or 'reviews') if w['type'] == 'reviews' else w['type']) + ')',
                }
                for w in self._widgets()
            ],
        }
